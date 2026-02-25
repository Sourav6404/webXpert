"""
generator.py — WebXpert project code generator.

Generation strategy:
  1. Try Gemini Flash → beautiful, real AI-generated code.
  2. Fall back to built-in skeleton templates if key is missing / API errors.
Always include `preview/index.html` — a single self-contained HTML file for
the live iframe preview in the frontend.
"""

import json
import io
import re
import os
import zipfile
import textwrap


# ─── Gemini helpers ───────────────────────────────────────────────────────────

def _gemini_api_key():
    """Read API key from Django settings (which reads from .env)."""
    try:
        from django.conf import settings
        key = getattr(settings, 'GEMINI_API_KEY', '') or ''
    except Exception:
        key = ''
    if not key:
        key = os.environ.get('GEMINI_API_KEY', '')
    return key.strip()


def _page_content_instructions(pages, name, prompt):
    """Generate page-specific content instructions based on what pages the user selected."""
    page_instructions = []
    for page in pages:
        p = page.lower().strip()
        if p in ('home', 'index', 'landing', 'main'):
            page_instructions.append(f"""
  PAGE: home.html / Hero & Landing
  - Stunning animated hero with large gradient title, compelling subtitle based on: '{prompt}'
  - Animated statistics/numbers row (e.g. users, ratings, uptime — relevant to the project)
  - Features section with 3-6 icon cards, each with a real feature name and description
  - Testimonials or social proof section if applicable
  - Final CTA section with gradient background and action buttons""")
        elif p in ('about', 'about-us', 'company', 'team'):
            page_instructions.append(f"""
  PAGE: about.html / About Us
  - Company/project story section with compelling narrative about {name}
  - Team member cards with names, roles, and emoji avatars
  - Mission & Vision section with two side-by-side highlight boxes
  - Company values grid with icons
  - Timeline or milestones section""")
        elif p in ('contact', 'contact-us', 'support', 'help'):
            page_instructions.append(f"""
  PAGE: contact.html / Contact
  - Contact form with Name, Email, Subject, Message fields and a styled Submit button
  - Contact info cards (email, phone, location) arranged in a row
  - Map embed placeholder with a styled box
  - Social media links section
  - FAQ accordion section with 3-4 relevant questions about {name}""")
        elif p in ('auth', 'login', 'signin', 'signup', 'register'):
            page_instructions.append(f"""
  PAGE: auth.html / Authentication
  - Two-panel layout: left side is a branded illustration/gradient with testimonial quote, right side is the form
  - Login form with email and password fields, 'Forgot Password?' link, and Sign In button
  - Divider 'OR' with social login buttons (Google, GitHub style)
  - Toggle link to switch between Login and Register mode
  - Register fields: Full Name, Email, Password, Confirm Password""")
        elif p in ('pricing', 'plans', 'subscription'):
            page_instructions.append(f"""
  PAGE: pricing.html / Pricing
  - Monthly/Annual toggle switch at the top
  - 3 pricing cards: Free, Pro (highlighted/recommended), Enterprise
  - Each card: price, badge, feature checklist with checkmarks, CTA button
  - Highlight the middle 'Pro' card with a gradient border and 'Most Popular' badge
  - FAQs about pricing below the cards""")
        elif p in ('blog', 'news', 'articles', 'posts'):
            page_instructions.append(f"""
  PAGE: blog.html / Blog
  - Featured post hero card at top (large image placeholder, title, excerpt, date)
  - 6 blog post cards in a 3-column responsive grid
  - Each card: category tag, title, excerpt, author avatar, date, read time
  - Sidebar with Search, Categories, Recent Posts, Tags sections
  - Newsletter subscription banner""")
        elif p in ('portfolio', 'works', 'projects', 'gallery', 'showcase'):
            page_instructions.append(f"""
  PAGE: portfolio.html / Portfolio / Gallery
  - Filter tabs at top (All, Category 1, Category 2, etc. — relevant to {name})
  - Masonry-style or grid layout with project cards
  - Each card: image placeholder with gradient overlay, project name, tags, hover overlay with View/GitHub links
  - Featured project section at top with larger display
  - Stats row: Projects completed, Happy clients, etc.""")
        elif p in ('services', 'features', 'solutions', 'offerings'):
            page_instructions.append(f"""
  PAGE: services.html / Services
  - Full-width hero with service overview headline
  - Service cards in 2-3 column grid, each with icon, title, description, price hint, and CTA
  - Process/How-It-Works section with numbered steps and connecting line
  - Comparison table: Basic, Standard, Premium tiers
  - Testimonials strip at bottom""")
        elif p in ('dashboard', 'admin', 'panel'):
            page_instructions.append(f"""
  PAGE: dashboard.html / Dashboard
  - Sidebar navigation with icons and active states
  - Top header bar with search, notifications bell, user avatar
  - Stats overview row: 4 KPI cards with icons, numbers, and trend arrows
  - Chart placeholder area (styled boxes showing chart outlines)
  - Recent activity table with avatar, name, action, time, status badge
  - Quick action buttons""")
        elif p in ('product', 'products', 'shop', 'store', 'catalog', 'ecommerce'):
            page_instructions.append(f"""
  PAGE: products.html / Products / Shop
  - Search and filter bar with category dropdowns and sort options
  - Product grid (3-4 columns): each card with image placeholder, name, price, rating stars, Add to Cart button
  - Sale badge on some products
  - Wishlist heart icon on hover
  - Pagination at bottom
  - Featured/Hero product banner at top""")
        elif p in ('faq', 'faqs', 'help', 'support'):
            page_instructions.append(f"""
  PAGE: faq.html / FAQ
  - Accordion-style FAQ items with smooth expand/collapse animation
  - Categorized tabs: General, Billing, Technical, Account
  - Search box to filter questions
  - 8-10 relevant Q&A pairs specific to '{prompt}'
  - Contact support CTA at the bottom""")
        else:
            page_instructions.append(f"""
  PAGE: {p}.html / {p.capitalize()}
  - Relevant hero section for '{p}' in context of: '{prompt}'
  - 2-3 content sections with real, relevant text and imagery placeholders
  - Calls-to-action consistent with {name}'s goals""")
    return '\n'.join(page_instructions)


def _detect_project_type(prompt):
    """Detect the type of project to apply appropriate design palette."""
    p = prompt.lower()
    if any(k in p for k in ['shop', 'store', 'ecommerce', 'sell', 'product', 'cart', 'buy', 'marketplace']):
        return 'ecommerce', '#f59e0b', '#ef4444', '#0f172a'  # amber + red
    elif any(k in p for k in ['health', 'medical', 'doctor', 'hospital', 'clinic', 'fitness', 'wellness']):
        return 'health', '#10b981', '#06b6d4', '#0a1628'  # green + cyan
    elif any(k in p for k in ['finance', 'bank', 'invest', 'crypto', 'money', 'trading']):
        return 'finance', '#6366f1', '#0ea5e9', '#060d1a'  # indigo + blue
    elif any(k in p for k in ['education', 'learn', 'course', 'school', 'university', 'tutor', 'teach']):
        return 'education', '#8b5cf6', '#ec4899', '#0d0d1a'  # purple + pink
    elif any(k in p for k in ['portfolio', 'creative', 'design', 'art', 'photography', 'agency']):
        return 'creative', '#f43f5e', '#f97316', '#0f0f0f'  # rose + orange dark
    elif any(k in p for k in ['saas', 'software', 'app', 'tool', 'platform', 'dashboard', 'analytics']):
        return 'saas', '#6366f1', '#8b5cf6', '#050d1e'  # indigo/purple deep
    elif any(k in p for k in ['restaurant', 'food', 'cafe', 'menu', 'recipe', 'delivery']):
        return 'food', '#f97316', '#eab308', '#120a00'  # orange + yellow dark
    elif any(k in p for k in ['real estate', 'property', 'house', 'rent', 'mortgage']):
        return 'realestate', '#10b981', '#6366f1', '#070d12'  # green + indigo
    else:
        return 'default', '#6366f1', '#8b5cf6', '#0f172a'  # classic indigo/purple


def _build_gemini_prompt(name, prompt, pages, frontend, backend, database):
    pages_list = ', '.join(p.capitalize() for p in pages)
    pages_file_list = ', '.join(f'frontend/{p.lower()}.html' for p in pages)
    page_instructions = _page_content_instructions(pages, name, prompt)
    project_type, accent1, accent2, bg_dark = _detect_project_type(prompt)

    # Build page-specific nav links
    nav_links_desc = ' | '.join(p.capitalize() for p in pages)

    return f"""You are an elite UI/UX designer and senior full-stack developer. Your task is to generate a STUNNING, fully customized, production-quality website that perfectly matches the user's specific requirements.

═══════════════════════════════════════════
  PROJECT CONTEXT
═══════════════════════════════════════════
Project Name: {name}
User Description: "{prompt}"
Project Type Detected: {project_type}
Selected Pages: {pages_list}
Frontend: {frontend} | Backend: {backend} | Database: {database}

═══════════════════════════════════════════
  CRITICAL REQUIREMENTS (MUST FOLLOW)
═══════════════════════════════════════════
1. CUSTOMIZE EVERYTHING to match '{prompt}' — every word of content, every section, must be tailored to THIS specific project. Zero generic filler.
2. PAGES: Generate EXACTLY these pages: [{pages_list}]. Each page must be distinct and fully realized.
3. DESIGN SYSTEM:
   - Background: {bg_dark} (dark, near-black)
   - Primary Accent: {accent1}
   - Secondary Accent: {accent2}
   - Cards/Surface: slightly lighter than bg (#1a2540 or similar)
   - Text: #f1f5f9 (primary), #94a3b8 (secondary)
   - Import 'Inter' from Google Fonts for body + 'Poppins' for headings
   - Every interactive element must have hover effects and transitions
4. VISUAL EXCELLENCE:
   - Glassmorphism cards: `background: rgba(255,255,255,0.05); backdrop-filter: blur(20px); border: 1px solid rgba(255,255,255,0.1);`
   - Gradient text for headings: `background: linear-gradient(135deg, {accent1}, {accent2}); -webkit-background-clip: text; -webkit-text-fill-color: transparent;`
   - Animated gradient hero: `background: radial-gradient(ellipse at top, rgba({accent1[1:]},0.3) 0%, transparent 70%), linear-gradient({bg_dark}, #0f172a);`
   - Floating/glowing elements with CSS animations
   - Card hover: `transform: translateY(-8px); box-shadow: 0 20px 60px rgba(0,0,0,0.4);`
   - Gradient CTA buttons with glow effects
   - Fully responsive: desktop/tablet/mobile with hamburger menu
5. CONTENT AUTHENTICITY: Every text, feature name, price, statistic, testimonial must be INVENTED but REALISTIC for this specific project type. NO lorem ipsum. NO placeholder copy.

═══════════════════════════════════════════
  PAGE-SPECIFIC CONTENT INSTRUCTIONS
═══════════════════════════════════════════
{page_instructions}

═══════════════════════════════════════════
  NAVIGATION
═══════════════════════════════════════════
- Sticky navbar with glassmorphism effect
- Logo: '⚡ {name}' with gradient
- Nav links for ALL pages: {nav_links_desc}
- Hamburger menu for mobile (toggle via JS)
- CTA button in navbar (e.g. 'Get Started', 'Start Free', 'Login')

═══════════════════════════════════════════
  FOOTER
═══════════════════════════════════════════
- Multi-column footer with: Brand info & tagline, Quick Links, Pages Links, Contact info
- Social media row with styled icon buttons
- Copyright: © 2026 {name}. All rights reserved.
- Newsletter subscription input

═══════════════════════════════════════════
  OUTPUT FORMAT
═══════════════════════════════════════════
Return ONLY a pure JSON object (no markdown fences, no comments, no explanation outside the JSON).
JSON keys are file paths, values are complete file content strings.

REQUIRED FILES:
1. "preview/index.html" — COMPLETELY SELF-CONTAINED HTML for the home page preview.
   CRITICAL: ALL CSS inside <style> tags (use @import for Google Fonts only). ALL JS inside <script> tags. NO external CSS files referenced. This file must render perfectly standalone in an iframe with full navbar + hero + sections + footer.

2. "frontend/style.css" — Complete shared stylesheet used by all page HTML files

3. "frontend/app.js" — JavaScript: mobile nav toggle, smooth scroll, scroll animations, any interactive UI

4. For EACH page ({pages_file_list}): A complete HTML file that uses <link rel="stylesheet" href="style.css"> and <script src="app.js"></script>

Every HTML page must have: proper <meta> tags, <title> = '[PageName] | {name}', navbar linking to ALL pages, unique and full content for that page, and footer.

Return ONLY the JSON object starting with {{ and ending with }}"""


def _call_gemini(prompt_text):
    """
    Call Gemini via REST API directly (stdlib urllib only — no SDK).
    The generativelanguage.googleapis.com endpoint is confirmed reachable.
    Tries: gemini-2.0-flash-lite -> gemini-2.0-flash -> gemini-1.5-flash
    Returns dict of {filepath: content} or None.
    """
    api_key = _gemini_api_key()
    if not api_key or api_key.startswith('your_'):
        return None

    import urllib.request
    import urllib.error

    models_to_try = [
        'gemini-2.0-flash-lite',     # lowest quota usage
        'gemini-2.5-flash-lite',     # next cheapest
        'gemini-2.0-flash',          # standard
        'gemini-2.5-flash',          # best quality free tier
    ]

    payload = json.dumps({
        'contents': [{'parts': [{'text': prompt_text}]}],
        'generationConfig': {
            'temperature': 0.85,
            'maxOutputTokens': 65536,
            'responseMimeType': 'text/plain',
        }
    }).encode('utf-8')

    for model_name in models_to_try:
        url = (
            'https://generativelanguage.googleapis.com/v1beta/models/'
            f'{model_name}:generateContent?key={api_key}'
        )
        try:
            print(f'[WebXpert] Calling Gemini REST: {model_name}')
            req = urllib.request.Request(
                url, data=payload,
                headers={'Content-Type': 'application/json'},
                method='POST'
            )
            with urllib.request.urlopen(req, timeout=90) as resp:
                body = json.loads(resp.read().decode('utf-8'))

            text = (
                body.get('candidates', [{}])[0]
                    .get('content', {})
                    .get('parts', [{}])[0]
                    .get('text', '')
            ).strip()

            if not text:
                print(f'[WebXpert] {model_name} returned empty text')
                continue

            # Strip markdown fences
            text = re.sub(r'^```(?:json)?\s*\n?', '', text, flags=re.MULTILINE)
            text = re.sub(r'\n?```\s*$', '', text, flags=re.MULTILINE)
            text = text.strip()

            # Extract JSON object
            match = re.search(r'\{.*\}', text, re.DOTALL)
            if match:
                text = match.group(0)

            data = json.loads(text)
            if isinstance(data, dict) and len(data) > 0:
                print(f'[WebXpert] Gemini success ({model_name}): {len(data)} files')
                return data

        except urllib.error.HTTPError as e:
            body_text = e.read().decode('utf-8', errors='ignore')
            if e.code == 429 or 'RESOURCE_EXHAUSTED' in body_text:
                print(f'[WebXpert] {model_name} quota exceeded, trying next...')
                continue
            print(f'[WebXpert] {model_name} HTTP {e.code}: {body_text[:200]}')
            continue
        except Exception as exc:
            print(f'[WebXpert] {model_name} error: {exc}')
            continue

    return None


# ─── Skeleton template helpers (fallback) ─────────────────────────────────────

def _skeleton_preview_html(name, prompt, pages):
    """Beautiful standalone HTML preview page (used when Gemini is unavailable)."""
    project_type, accent1, accent2, bg_dark = _detect_project_type(prompt)
    nav_links = '\n'.join(
        f'<a href="{p}.html">{p.capitalize()}</a>' for p in pages
    )
    # Page-specific icons and descriptions
    page_icons = {
        'home': '🏠', 'about': '👥', 'contact': '📬', 'auth': '🔐',
        'login': '🔐', 'signup': '✨', 'pricing': '💎', 'blog': '📝',
        'portfolio': '🎨', 'works': '🗂️', 'services': '⚙️', 'features': '⚡',
        'dashboard': '📊', 'products': '🛍️', 'shop': '🛒', 'faq': '❓',
        'gallery': '🖼️', 'team': '👨‍💼', 'careers': '🚀', 'docs': '📖',
    }
    page_descs = {
        'home': f'Discover everything {name} has to offer on our beautiful home page.',
        'about': f'Learn the story behind {name} and meet our passionate team.',
        'contact': f'Get in touch with {name}. We\'re here to help you 24/7.',
        'auth': f'Securely sign in or create your {name} account in seconds.',
        'login': f'Log in to your {name} account to access all features.',
        'pricing': f'Transparent pricing for every stage of your journey with {name}.',
        'blog': f'Read the latest insights, tips, and updates from the {name} team.',
        'portfolio': f'Explore our curated portfolio of work done through {name}.',
        'services': f'Comprehensive services tailored to your needs by {name}.',
        'dashboard': f'Your personalized control center for managing everything in {name}.',
        'products': f'Browse our full catalog of premium products available on {name}.',
        'shop': f'Shop the best selection curated for you by {name}.',
        'faq': f'Find quick answers to the most common questions about {name}.',
        'gallery': f'View stunning visuals and creative work showcased by {name}.',
    }
    feature_cards = '\n'.join(f"""
        <div class="card">
            <div class="card-icon">{page_icons.get(p.lower(), '✨')}</div>
            <h3>{p.capitalize()}</h3>
            <p>{page_descs.get(p.lower(), f'The {p} section of {name} — built for a seamless user experience.')}</p>
            <a href="{p}.html" class="card-link">Explore {p.capitalize()} →</a>
        </div>""" for p in pages[:6]
    )
    stats_items = '\n'.join(
        f'<div class="stat"><div class="stat-num">{v}</div><div class="stat-label">{l}</div></div>'
        for v, l in [('10K+', 'Happy Users'), ('99.9%', 'Uptime'), ('4.9★', 'User Rating'), ('24/7', 'Support')]
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8"/>
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <meta name="description" content="{prompt}">
  <title>{name} — Home</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&family=Poppins:wght@700;800;900&display=swap" rel="stylesheet">
  <style>
    *, *::before, *::after {{ box-sizing: border-box; margin: 0; padding: 0; }}
    :root {{
      --bg: {bg_dark}; --surface: rgba(255,255,255,0.04);
      --accent: {accent1}; --accent2: {accent2};
      --text: #f1f5f9; --muted: #94a3b8;
      --border: rgba(255,255,255,0.08);
    }}
    body {{ font-family: 'Inter', sans-serif; background: var(--bg); color: var(--text); line-height: 1.6; overflow-x: hidden; }}
    /* NAV */
    nav {{
      position: sticky; top: 0; z-index: 100;
      background: rgba(5,13,30,0.8); backdrop-filter: blur(20px);
      border-bottom: 1px solid var(--border);
      display: flex; align-items: center; justify-content: space-between;
      padding: 1rem 2.5rem;
    }}
    .logo {{ font-family: 'Poppins', sans-serif; font-size: 1.3rem; font-weight: 800;
      background: linear-gradient(135deg,{accent1},{accent2}); -webkit-background-clip:text;
      -webkit-text-fill-color:transparent; background-clip:text; text-decoration:none; }}
    .nav-links {{ display:flex; align-items:center; gap:0.25rem; }}
    nav a {{ color: var(--muted); text-decoration: none; font-size: 0.875rem; font-weight: 500;
      padding: 0.4rem 0.75rem; border-radius:0.5rem; transition: all .2s; }}
    nav a:hover {{ color:var(--text); background:var(--surface); }}
    .nav-cta {{ background:linear-gradient(135deg,{accent1},{accent2}) !important;
      color:#fff !important; padding:0.45rem 1.1rem !important; border-radius:2rem !important;}}
    /* HERO */
    .hero {{
      min-height: 90vh; display: flex; align-items: center; justify-content: center;
      text-align: center; padding: 5rem 2rem 4rem;
      background: radial-gradient(ellipse 80% 70% at 50% -10%, {accent1}40 0%, transparent 65%),
                  radial-gradient(ellipse 50% 50% at 80% 50%, {accent2}20 0%, transparent 60%);
      position: relative; overflow:hidden;
    }}
    .hero::before {{ content:''; position:absolute; inset:0;
      background: url("data:image/svg+xml,%3Csvg width='60' height='60' viewBox='0 0 60 60' xmlns='http://www.w3.org/2000/svg'%3E%3Cg fill='none' fill-rule='evenodd'%3E%3Cg fill='%236366f1' fill-opacity='0.04'%3E%3Ccircle cx='30' cy='30' r='2'/%3E%3C/g%3E%3C/g%3E%3C/svg%3E");
      pointer-events:none; }}
    .hero-inner {{ max-width: 820px; position:relative; animation: fadeUp .9s ease; }}
    .hero-badge {{
      display: inline-flex; align-items:center; gap:.4rem;
      background: rgba(99,102,241,.12); color: {accent1};
      border: 1px solid {accent1}50; border-radius: 9999px;
      padding: .4rem 1.1rem; font-size: .8rem; font-weight: 700; letter-spacing:.06em;
      text-transform:uppercase; margin-bottom: 1.75rem;
    }}
    h1 {{ font-family:'Poppins',sans-serif; font-size: clamp(2.2rem,6.5vw,4.5rem); font-weight: 900; line-height: 1.08;
      background: linear-gradient(135deg,#fff 40%,{accent2}); -webkit-background-clip:text;
      -webkit-text-fill-color:transparent; background-clip:text; margin-bottom: 1.5rem; }}
    .hero-sub {{ font-size: 1.15rem; color: var(--muted); line-height: 1.75; margin-bottom: 2.5rem; max-width:580px; margin-left:auto; margin-right:auto; }}
    .btn-group {{ display: flex; gap: 1rem; justify-content: center; flex-wrap: wrap; }}
    .btn {{
      padding: .8rem 2.2rem; border-radius: 9999px; font-size: .95rem;
      font-weight: 600; cursor: pointer; border: none; transition: all .3s; text-decoration: none;
      font-family:'Inter',sans-serif; display:inline-flex; align-items:center; gap:.4rem;
    }}
    .btn-primary {{
      background: linear-gradient(135deg,{accent1},{accent2}); color: #fff;
      box-shadow: 0 0 30px {accent1}60;
    }}
    .btn-primary:hover {{ transform: translateY(-3px); box-shadow: 0 0 50px {accent1}90; }}
    .btn-outline {{
      background: transparent; color: var(--text);
      border: 1.5px solid {accent1}60; backdrop-filter:blur(8px);
    }}
    .btn-outline:hover {{ border-color: {accent1}; background: {accent1}15; transform:translateY(-2px); }}
    /* STATS */
    .stats-row {{
      display: flex; justify-content:center; gap: 3rem; flex-wrap:wrap;
      padding: 3rem 2rem; border-top: 1px solid var(--border); border-bottom: 1px solid var(--border);
      background: var(--surface);
    }}
    .stat {{ text-align:center; }}
    .stat-num {{ font-family:'Poppins',sans-serif; font-size:2rem; font-weight:900;
      background:linear-gradient(135deg,{accent1},{accent2}); -webkit-background-clip:text;
      -webkit-text-fill-color:transparent; background-clip:text; }}
    .stat-label {{ font-size:.8rem; color:var(--muted); font-weight:600; text-transform:uppercase; letter-spacing:.07em; margin-top:.2rem; }}
    /* SECTIONS */
    .section {{ padding: 5rem 2rem; max-width: 1200px; margin: 0 auto; }}
    .section-badge {{ display:inline-block; color:{accent1}; font-size:.77rem; font-weight:700;
      letter-spacing:.12em; text-transform:uppercase; margin-bottom:.6rem;
      background:{accent1}18; padding:.3rem .9rem; border-radius:9999px; }}
    .section h2 {{ font-family:'Poppins',sans-serif; font-size:clamp(1.6rem,4vw,2.75rem); font-weight:800;
      margin-bottom:.9rem; text-align:center; }}
    .section-sub {{ text-align:center; color:var(--muted); font-size:1rem; margin-bottom:3rem;
      max-width:580px; margin-left:auto; margin-right:auto; }}
    .grid {{ display:grid; grid-template-columns:repeat(auto-fill,minmax(280px,1fr)); gap:1.5rem; }}
    .card {{
      background: var(--surface); border: 1px solid var(--border);
      border-radius: 1.25rem; padding: 2rem;
      backdrop-filter: blur(16px); transition: all .35s; position:relative; overflow:hidden;
    }}
    .card::before {{ content:''; position:absolute; top:0; left:0; right:0; height:2px;
      background:linear-gradient(90deg,{accent1},{accent2}); opacity:0; transition:opacity .3s; }}
    .card:hover {{ transform: translateY(-8px); border-color: {accent1}40;
      box-shadow: 0 20px 60px rgba(0,0,0,0.4); }}
    .card:hover::before {{ opacity:1; }}
    .card-icon {{ font-size: 2.25rem; margin-bottom: 1rem; }}
    .card h3 {{ font-size: 1.1rem; font-weight: 700; margin-bottom: .5rem; }}
    .card p {{ color: var(--muted); font-size: .875rem; line-height: 1.65; margin-bottom:.9rem; }}
    .card-link {{ color:{accent1}; font-size:.85rem; font-weight:600; text-decoration:none; transition:gap .2s; display:inline-flex; align-items:center; gap:.3rem; }}
    .card-link:hover {{ gap:.6rem; }}
    /* CTA SECTION */
    .cta-section {{
      background: linear-gradient(135deg,{accent1}22,{accent2}22); border:1px solid {accent1}30;
      border-radius:2rem; padding:4rem 2rem; text-align:center; margin:0 2rem 4rem;
      position:relative; overflow:hidden;
    }}
    .cta-section h2 {{ font-family:'Poppins',sans-serif; font-size:clamp(1.5rem,4vw,2.5rem); font-weight:900; margin-bottom:1rem; }}
    .cta-section p {{ color:var(--muted); margin-bottom:2rem; }}
    /* FOOTER */
    footer {{
      background: rgba(0,0,0,0.4); border-top: 1px solid var(--border);
      padding: 3rem 2.5rem 1.5rem; color: var(--muted); font-size: .875rem;
    }}
    .footer-grid {{ display:grid; grid-template-columns:2fr 1fr 1fr; gap:2rem; max-width:900px; margin:0 auto 2rem; }}
    .footer-brand .logo {{ font-size:1.1rem; display:inline-block; margin-bottom:.75rem; -webkit-text-fill-color:unset; background:linear-gradient(135deg,{accent1},{accent2}); -webkit-background-clip:text; -webkit-text-fill-color:transparent; }}
    .footer-col h4 {{ color:var(--text); font-size:.85rem; font-weight:700; margin-bottom:.75rem; letter-spacing:.04em; }}
    .footer-col a {{ display:block; color:var(--muted); text-decoration:none; font-size:.83rem; margin-bottom:.4rem; transition:color .2s; }}
    .footer-col a:hover {{ color:var(--text); }}
    .footer-bottom {{ border-top:1px solid var(--border); padding-top:1.25rem; text-align:center; font-size:.8rem; max-width:900px; margin:0 auto; }}
    /* ANIMATIONS */
    @keyframes fadeUp {{ from {{ opacity:0; transform:translateY(28px); }} to {{ opacity:1; transform:translateY(0); }} }}
    @media(max-width:768px) {{
      .nav-links {{ display:none; }}
      .stats-row {{ gap:1.5rem; }}
      .footer-grid {{ grid-template-columns:1fr; }}
    }}
  </style>
</head>
<body>
  <nav>
    <a class="logo" href="#">⚡ {name}</a>
    <div class="nav-links">
      {nav_links}
      <a href="{'auth' if 'auth' in pages else (pages[0] + '.html')}" class="nav-cta">Get Started</a>
    </div>
  </nav>

  <section class="hero">
    <div class="hero-inner">
      <div class="hero-badge">🚀 Powered by WebXpert AI</div>
      <h1>{name}</h1>
      <p class="hero-sub">{prompt}</p>
      <div class="btn-group">
        <a href="{'auth.html' if 'auth' in pages else '#'}" class="btn btn-primary">Get Started Free →</a>
        <a href="{'about.html' if 'about' in pages else '#features'}" class="btn btn-outline">Learn More</a>
      </div>
    </div>
  </section>

  <div class="stats-row">
    {stats_items}
  </div>

  <div class="section" id="features">
    <p class="section-badge">✦ Our Pages</p>
    <h2>Everything in {name}</h2>
    <p class="section-sub">Explore each section crafted for the best experience.</p>
    <div class="grid">
      {feature_cards}
    </div>
  </div>

  <div class="cta-section">
    <h2>Ready to get started with {name}?</h2>
    <p>Join thousands of users who trust {name} every day.</p>
    <div class="btn-group">
      <a href="{'auth.html' if 'auth' in pages else '#'}" class="btn btn-primary">Start for Free →</a>
      <a href="{'contact.html' if 'contact' in pages else '#'}" class="btn btn-outline">Contact Us</a>
    </div>
  </div>

  <footer>
    <div class="footer-grid">
      <div class="footer-brand">
        <div class="logo">⚡ {name}</div>
        <p>Built with passion using WebXpert AI.</p>
      </div>
      <div class="footer-col">
        <h4>Pages</h4>
        {chr(10).join(f'<a href="{p}.html">{p.capitalize()}</a>' for p in pages[:4])}
      </div>
      <div class="footer-col">
        <h4>Contact</h4>
        <a href="#">hello@{name.lower().replace(' ','')}.com</a>
        <a href="#">@{name.lower().replace(' ','')}</a>
      </div>
    </div>
    <div class="footer-bottom">
      <p>© 2026 <strong>{name}</strong>. Built with ⚡ WebXpert AI. All rights reserved.</p>
    </div>
  </footer>

  <script>
    // Smooth scroll
    document.querySelectorAll('a[href^="#"]').forEach(a => {{
      a.addEventListener('click', e => {{
        const t = document.querySelector(a.getAttribute('href'));
        if (t) {{ e.preventDefault(); t.scrollIntoView({{behavior:'smooth'}}); }}
      }});
    }});
  </script>
</body>
</html>"""


def _skeleton_html_page(page_name, project_name, pages):
    nav_links = '\n'.join(
        f'    <a href="{p}.html">{p.capitalize()}</a>' for p in pages
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8"/>
  <meta name="viewport" content="width=device-width,initial-scale=1.0"/>
  <title>{page_name} | {project_name}</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="style.css"/>
</head>
<body>
  <nav class="navbar">
    <div class="logo">⚡ {project_name}</div>
    <div class="nav-links">
{nav_links}
    </div>
  </nav>
  <main class="page-hero">
    <div class="hero-badge">📄 {page_name}</div>
    <h1>{page_name}</h1>
    <p>This is the <strong>{page_name}</strong> page of {project_name}.</p>
  </main>
  <footer class="footer">
    <p>© 2026 {project_name}. Built with WebXpert.</p>
  </footer>
  <script src="app.js"></script>
</body>
</html>"""


def _skeleton_html_css():
    return """\
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
:root {
  --bg: #0f172a; --bg2: #1e293b;
  --accent: #6366f1; --accent2: #8b5cf6;
  --text: #f1f5f9; --muted: #94a3b8; --border: rgba(99,102,241,0.2);
}
body { font-family: 'Inter', sans-serif; background: var(--bg); color: var(--text); }
.navbar {
  position: sticky; top: 0; z-index: 100;
  background: rgba(15,23,42,0.85); backdrop-filter: blur(16px);
  border-bottom: 1px solid var(--border);
  display: flex; align-items: center; justify-content: space-between;
  padding: 1rem 2rem;
}
.logo { font-size: 1.2rem; font-weight: 800;
  background: linear-gradient(135deg,#6366f1,#8b5cf6);
  -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text; }
.nav-links a { color: var(--muted); text-decoration: none; font-size: .875rem; font-weight: 500; margin-left: 1.5rem; transition: color .2s; }
.nav-links a:hover { color: var(--text); }
.page-hero { min-height: 60vh; display: flex; flex-direction: column; align-items: center; justify-content: center;
  text-align: center; padding: 4rem 2rem;
  background: radial-gradient(ellipse 80% 60% at 50% 0%, rgba(99,102,241,.2) 0%, transparent 70%); }
.hero-badge { display: inline-block; background: rgba(99,102,241,.15); color: #818cf8;
  border: 1px solid rgba(99,102,241,.4); border-radius: 9999px;
  padding: .35rem 1rem; font-size: .8rem; font-weight: 600; margin-bottom: 1rem; }
h1 { font-size: clamp(2rem,5vw,3rem); font-weight: 900; margin-bottom: 1rem;
  background: linear-gradient(135deg,#f1f5f9,#818cf8);
  -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text; }
p { color: var(--muted); line-height: 1.7; }
.footer { background: #0b1120; border-top: 1px solid var(--border);
  padding: 2.5rem 2rem; text-align: center; color: var(--muted); font-size: .875rem; }
"""


def _skeleton_html_js():
    return """\
// WebXpert Generated — app.js
document.addEventListener('DOMContentLoaded', () => {
  // Smooth scroll for anchor links
  document.querySelectorAll('a[href^="#"]').forEach(a => {
    a.addEventListener('click', e => {
      const target = document.querySelector(a.getAttribute('href'));
      if (target) { e.preventDefault(); target.scrollIntoView({ behavior: 'smooth' }); }
    });
  });

  // Fade-in on scroll
  const observer = new IntersectionObserver(
    entries => entries.forEach(e => { if (e.isIntersecting) e.target.classList.add('visible'); }),
    { threshold: 0.1 }
  );
  document.querySelectorAll('.card, .section').forEach(el => observer.observe(el));
});
"""


def _react_page_gemini(page_name, project_name):
    return f"""\
import React from 'react';
import './App.css';

const {page_name}Page = () => {{
  return (
    <div className="page">
      <div className="page-hero">
        <div className="hero-badge">📄 {page_name}</div>
        <h1>{page_name}</h1>
        <p>This is the {page_name} page of <strong>{project_name}</strong>.</p>
      </div>
    </div>
  );
}};

export default {page_name}Page;
"""


def _react_app_js(project_name, pages):
    page_imports = "\n".join(
        f"import {p.capitalize()}Page from './pages/{p.capitalize()}Page';"
        for p in pages
    )
    routes = "\n".join(
        f'          <Route path="/{p}" element={{<{p.capitalize()}Page />}} />'
        for p in pages
    )
    return f"""\
import React from 'react';
import {{ BrowserRouter as Router, Routes, Route, Link }} from 'react-router-dom';
{page_imports}
import './App.css';

function Navbar() {{
  return (
    <nav className="navbar">
      <div className="logo">⚡ {project_name}</div>
      <div className="nav-links">
        {" ".join(f'<Link to="/{p}">{p.capitalize()}</Link>' for p in pages)}
      </div>
    </nav>
  );
}}

function App() {{
  return (
    <Router>
      <Navbar />
      <Routes>
        <Route path="/" element={{<{pages[0].capitalize() if pages else 'Home'}Page />}} />
{routes}
      </Routes>
    </Router>
  );
}}

export default App;
"""


def _react_app_css():
    return """\
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
:root {
  --bg: #0f172a; --bg2: #1e293b;
  --accent: #6366f1; --accent2: #8b5cf6;
  --text: #f1f5f9; --muted: #94a3b8; --border: rgba(99,102,241,0.2);
}
body { font-family: 'Inter', sans-serif; background: var(--bg); color: var(--text); }
.navbar {
  position: sticky; top: 0; z-index: 100;
  background: rgba(15,23,42,0.85); backdrop-filter: blur(16px);
  border-bottom: 1px solid var(--border);
  display: flex; align-items: center; justify-content: space-between;
  padding: 1rem 2rem;
}
.logo { font-size: 1.2rem; font-weight: 800;
  background: linear-gradient(135deg,#6366f1,#8b5cf6);
  -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text; }
.nav-links a { color: var(--muted); text-decoration: none; font-size: .875rem; font-weight: 500; margin-left: 1.5rem; transition: color .2s; }
.nav-links a:hover { color: var(--text); }
.page-hero { min-height: 70vh; display: flex; flex-direction: column; align-items: center;
  justify-content: center; text-align: center; padding: 4rem 2rem;
  background: radial-gradient(ellipse 80% 60% at 50% 0%, rgba(99,102,241,.2) 0%, transparent 70%); }
.hero-badge { display: inline-block; background: rgba(99,102,241,.15); color: #818cf8;
  border: 1px solid rgba(99,102,241,.4); border-radius: 9999px;
  padding: .35rem 1rem; font-size: .8rem; font-weight: 600; margin-bottom: 1rem; }
h1 { font-size: clamp(2rem,5vw,3.5rem); font-weight: 900; margin-bottom: 1rem;
  background: linear-gradient(135deg,#f1f5f9,#818cf8);
  -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text; }
p { color: var(--muted); line-height: 1.7; max-width: 600px; margin: 0 auto; }
"""


def _react_package_json(project_name):
    return json.dumps({
        "name": project_name.lower().replace(" ", "-"),
        "version": "1.0.0", "private": True,
        "dependencies": {
            "react": "^18.2.0", "react-dom": "^18.2.0",
            "react-router-dom": "^6.22.0", "react-scripts": "5.0.1"
        },
        "scripts": {"start": "react-scripts start", "build": "react-scripts build"},
        "browserslist": {
            "production": [">0.2%", "not dead", "not op_mini all"],
            "development": ["last 1 chrome version", "last 1 firefox version"]
        }
    }, indent=2)


def _react_index_js():
    return """\
import React from 'react';
import ReactDOM from 'react-dom/client';
import App from './App';

const root = ReactDOM.createRoot(document.getElementById('root'));
root.render(<React.StrictMode><App /></React.StrictMode>);
"""


def _react_public_html(name):
    return f"""\
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8"/>
  <meta name="viewport" content="width=device-width,initial-scale=1"/>
  <title>{name}</title>
</head>
<body><div id="root"></div></body>
</html>"""


def _django_models():
    return """\
from django.db import models

class Item(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self): return self.name
    class Meta: ordering = ['-created_at']
"""


def _django_views():
    return """\
from rest_framework import viewsets, permissions
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import Item
from .serializers import ItemSerializer

class ItemViewSet(viewsets.ModelViewSet):
    queryset = Item.objects.all()
    serializer_class = ItemSerializer
    permission_classes = [permissions.AllowAny]

@api_view(['GET'])
def health_check(request):
    return Response({'status': 'ok', 'message': 'API is running'})
"""


def _django_serializers():
    return """\
from rest_framework import serializers
from .models import Item

class ItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = Item
        fields = '__all__'
"""


def _django_urls():
    return """\
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register('items', views.ItemViewSet, basename='item')

urlpatterns = [
    path('', views.health_check),
    path('api/', include(router.urls)),
]
"""


def _django_settings(project_name, db_engine):
    db_map = {
        'postgresql': {'ENGINE': 'django.db.backends.postgresql',
                       'NAME': project_name.lower().replace(' ', '_') + '_db',
                       'USER': 'postgres', 'PASSWORD': 'your_password',
                       'HOST': 'localhost', 'PORT': '5432'},
        'mysql': {'ENGINE': 'django.db.backends.mysql',
                  'NAME': project_name.lower().replace(' ', '_') + '_db',
                  'USER': 'root', 'PASSWORD': 'your_password',
                  'HOST': 'localhost', 'PORT': '3306'},
    }
    db_config = json.dumps({'default': db_map.get(db_engine, db_map['postgresql'])}, indent=4)
    return f"""\
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent.parent
SECRET_KEY = 'change-me-in-production'
DEBUG = True
ALLOWED_HOSTS = ['*']
INSTALLED_APPS = [
    'django.contrib.admin', 'django.contrib.auth',
    'django.contrib.contenttypes', 'django.contrib.sessions',
    'django.contrib.messages', 'django.contrib.staticfiles',
    'rest_framework', 'corsheaders', 'api',
]
MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware',
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]
ROOT_URLCONF = 'config.urls'
WSGI_APPLICATION = 'config.wsgi.application'
DATABASES = {db_config}
STATIC_URL = '/static/'
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
CORS_ALLOW_ALL_ORIGINS = True
"""


def _nodejs_server(project_name):
    return """\
const express = require('express');
const cors = require('cors');
const app = express();

app.use(cors());
app.use(express.json());

app.get('/', (req, res) => res.json({ message: 'API running', project: '%s' }));
app.get('/api/items', (req, res) => res.json([]));

const PORT = process.env.PORT || 5000;
app.listen(PORT, () => console.log(`Server running on port ${PORT}`));
""" % project_name


def _nodejs_package_json(project_name):
    return json.dumps({
        "name": project_name.lower().replace(" ", "-") + "-backend",
        "version": "1.0.0", "main": "server.js",
        "scripts": {"start": "node server.js", "dev": "nodemon server.js"},
        "dependencies": {"express": "^4.18.0", "cors": "^2.8.5", "dotenv": "^16.0.0"},
        "devDependencies": {"nodemon": "^3.0.0"}
    }, indent=2)


def _readme(name, frontend, backend, database):
    run_fe = "npm install && npm start" if frontend in ['react', 'nextjs'] else "Open index.html in browser"
    run_be = "python manage.py runserver" if backend == 'django' else "npm install && npm start"
    return f"""\
# {name}

Generated by **WebXpert** — AI-Powered Website Generator with Gemini.

## Tech Stack
- Frontend: {frontend.upper()}
- Backend: {backend.upper()}
- Database: {database.upper()}

## Getting Started

### Frontend
```bash
cd frontend
{run_fe}
```

### Backend
```bash
cd backend
{run_be}
```

## License
MIT
"""


# ─── Main Generator ───────────────────────────────────────────────────────────

def generate_project_code(project):
    """
    Generate a complete project. Tries Gemini first for beautiful AI-generated
    frontend, falls back to styled skeleton templates.
    Returns (files_dict, zip_bytes).
    """
    name = project.project_name
    prompt = project.prompt or ''
    pages = project.pages or ['home', 'about', 'contact']
    frontend = project.frontend or 'html'
    backend = project.backend or 'django'
    database = project.database or 'postgresql'

    files = {}

    # ── Step 1: Try Gemini for frontend ───────────────────────────────────────
    gemini_prompt = _build_gemini_prompt(name, prompt, pages, frontend, backend, database)
    gemini_files = _call_gemini(gemini_prompt)

    if gemini_files and isinstance(gemini_files, dict):
        print(f'[WebXpert] Gemini generated {len(gemini_files)} files.')
        # Use Gemini's files as-is for frontend + preview
        for path, content in gemini_files.items():
            if isinstance(content, str):
                files[path] = content

        # Ensure preview/index.html always exists (Gemini might skip it)
        if 'preview/index.html' not in files:
            # Try to find home.html Gemini may have generated
            home_candidates = [k for k in files if 'home' in k.lower() and k.endswith('.html')]
            if home_candidates:
                files['preview/index.html'] = files[home_candidates[0]]
            else:
                files['preview/index.html'] = _skeleton_preview_html(name, prompt, pages)

        # Add React infrastructure if Gemini didn't generate it
        if frontend in ('react', 'nextjs'):
            if 'frontend/package.json' not in files:
                files['frontend/package.json'] = _react_package_json(name)
            if 'frontend/src/index.js' not in files:
                files['frontend/src/index.js'] = _react_index_js()
            if 'frontend/public/index.html' not in files:
                files['frontend/public/index.html'] = _react_public_html(name)
    else:
        # ── Step 2: Skeleton fallback ──────────────────────────────────────
        print('[WebXpert] Gemini unavailable — using skeleton templates.')
        files['preview/index.html'] = _skeleton_preview_html(name, prompt, pages)

        if frontend in ('react', 'nextjs'):
            files['frontend/package.json'] = _react_package_json(name)
            files['frontend/src/App.js'] = _react_app_js(name, pages)
            files['frontend/src/App.css'] = _react_app_css()
            files['frontend/src/index.js'] = _react_index_js()
            files['frontend/public/index.html'] = _react_public_html(name)
            for page in pages:
                files[f'frontend/src/pages/{page.capitalize()}Page.jsx'] = _react_page_gemini(page.capitalize(), name)
        else:
            # HTML/CSS
            files['frontend/style.css'] = _skeleton_html_css()
            files['frontend/app.js'] = _skeleton_html_js()
            for page in pages:
                files[f'frontend/{page}.html'] = _skeleton_html_page(page.capitalize(), name, pages)

    # ── Backend (always skeleton — backend is framework boilerplate) ───────
    if backend == 'django':
        files['backend/config/settings.py'] = _django_settings(name, database)
        files['backend/config/__init__.py'] = ''
        files['backend/config/urls.py'] = textwrap.dedent("""\
            from django.contrib import admin
            from django.urls import path, include
            urlpatterns = [
                path('admin/', admin.site.urls),
                path('', include('api.urls')),
            ]
        """)
        files['backend/config/wsgi.py'] = textwrap.dedent("""\
            import os
            from django.core.wsgi import get_wsgi_application
            os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
            application = get_wsgi_application()
        """)
        files['backend/api/__init__.py'] = ''
        files['backend/api/models.py'] = _django_models()
        files['backend/api/serializers.py'] = _django_serializers()
        files['backend/api/views.py'] = _django_views()
        files['backend/api/urls.py'] = _django_urls()
        files['backend/manage.py'] = textwrap.dedent("""\
            #!/usr/bin/env python
            import os, sys
            def main():
                os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
                from django.core.management import execute_from_command_line
                execute_from_command_line(sys.argv)
            if __name__ == '__main__': main()
        """)
        req = "Django>=4.2\ndjangorestaframework>=3.14\ndjango-cors-headers>=4.3\n"
        req += "psycopg2-binary>=2.9\n" if database == 'postgresql' else "mysqlclient>=2.1\n"
        files['backend/requirements.txt'] = req
    else:
        files['backend/server.js'] = _nodejs_server(name)
        files['backend/package.json'] = _nodejs_package_json(name)
        files['backend/.env.example'] = "PORT=5000\nDB_URL=your_db_url"

    # ── README + .gitignore ────────────────────────────────────────────────
    files['README.md'] = _readme(name, frontend, backend, database)
    files['.gitignore'] = "node_modules/\n__pycache__/\n*.pyc\n.env\nvenv/\ndist/\nbuild/\n"

    # ── Build ZIP ──────────────────────────────────────────────────────────
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, 'w', zipfile.ZIP_DEFLATED) as zf:
        for filepath, content in files.items():
            zf.writestr(f"{name}/{filepath}", content)
    buffer.seek(0)

    return files, buffer.read()
