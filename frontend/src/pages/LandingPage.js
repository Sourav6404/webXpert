import React, { useState } from 'react';
import Navbar from '../components/Navbar';
import AuthModal from '../components/AuthModal';
import { useAuth } from '../context/AuthContext';
import { useNavigate } from 'react-router-dom';
import './LandingPage.css';

const EXAMPLE_PROMPTS = [
    {
        id: 1,
        title: 'E-Commerce Store',
        prompt: 'Build a modern e-commerce store with product listings, cart, and checkout.',
        icon: '🛍️',
        tags: ['React', 'Django', 'PostgreSQL'],
        color: '#6366f1',
    },
    {
        id: 2,
        title: 'Developer Portfolio',
        prompt: 'Create a stunning portfolio with projects, skills, and contact form.',
        icon: '💼',
        tags: ['React', 'Node.js', 'MySQL'],
        color: '#06b6d4',
    },
    {
        id: 3,
        title: 'Blog Platform',
        prompt: 'Build a full blog CMS with categories, comments, and admin panel.',
        icon: '✍️',
        tags: ['Next.js', 'Django', 'PostgreSQL'],
        color: '#f472b6',
    },
    {
        id: 4,
        title: 'SaaS Dashboard',
        prompt: 'Generate a SaaS analytics dashboard with charts, user management, and billing.',
        icon: '📊',
        tags: ['React', 'Node.js', 'PostgreSQL'],
        color: '#10b981',
    },
];

const SERVICES = [
    { icon: '🤖', title: 'AI Generation', desc: 'Describe your idea in plain English and let AI craft the entire codebase.' },
    { icon: '⚡', title: 'Instant Deploy', desc: 'Get production-ready code instantly, downloadable as a ZIP.' },
    { icon: '🎨', title: 'Beautiful UI', desc: 'Modern, responsive designs with best-in-class component libraries.' },
    { icon: '🔒', title: 'Secure Auth', desc: 'JWT authentication, role-based access, and security best practices built in.' },
    { icon: '📦', title: 'Full Stack', desc: 'Frontend, backend, database, and API — everything generated together.' },
    { icon: '🛠️', title: 'Customizable', desc: 'Edit generated code, choose tech stacks, and add team members.' },
];

const TEAM = [
    { name: 'AI Engine', role: 'Powered by advanced language models', avatar: '🤖' },
    { name: 'React Team', role: 'Frontend architecture & UX', avatar: '⚛️' },
    { name: 'Django Core', role: 'Backend API & authentication', avatar: '🐍' },
    { name: 'PostgreSQL', role: 'Reliable data persistence', avatar: '🐘' },
];

export default function LandingPage() {
    const [authOpen, setAuthOpen] = useState(false);
    const [authMode, setAuthMode] = useState('login');
    const [prompt, setPrompt] = useState('');
    const [contactForm, setContactForm] = useState({ name: '', email: '', message: '' });
    const [contactSent, setContactSent] = useState(false);
    const { isAuthenticated } = useAuth();
    const navigate = useNavigate();

    const openAuth = (mode = 'login') => {
        setAuthMode(mode);
        setAuthOpen(true);
    };

    const handleGenerate = () => {
        if (!prompt.trim()) return;
        if (!isAuthenticated) {
            openAuth('login');
            return;
        }
        navigate('/dashboard', { state: { prompt } });
    };

    const handleExampleClick = (p) => {
        setPrompt(p.prompt);
        if (!isAuthenticated) {
            openAuth('login');
        } else {
            navigate('/dashboard', { state: { prompt: p.prompt } });
        }
    };

    const handleContact = (e) => {
        e.preventDefault();
        setContactSent(true);
        setContactForm({ name: '', email: '', message: '' });
        setTimeout(() => setContactSent(false), 4000);
    };

    return (
        <div className="landing">
            <Navbar onAuthOpen={openAuth} />

            {/* ── Hero ── */}
            <section id="home" className="hero-section">
                <div className="hero-bg-orb hero-orb-1" />
                <div className="hero-bg-orb hero-orb-2" />
                <div className="hero-bg-orb hero-orb-3" />
                <div className="hero-grid-overlay" />

                <div className="hero-content animate-fade-up">
                    <div className="hero-badge">
                        <span className="badge badge-primary">✨ AI-Powered · No Code Required</span>
                    </div>
                    <h1 className="hero-title">
                        We Know What <br />
                        <span className="gradient-text">You Want.</span><br />
                        Just Describe It.
                    </h1>
                    <p className="hero-subtitle">
                        Enter a simple prompt and WebXpert will generate your complete website instantly.<br />
                        Full-stack. Production-ready. Downloadable.
                    </p>

                    <div className="hero-input-wrap">
                        <div className="hero-input-box">
                            <span className="hero-input-icon">💡</span>
                            <textarea
                                id="hero-prompt"
                                className="hero-textarea"
                                placeholder="Describe your website... e.g. 'Build an e-commerce store with product listings, cart, and Stripe payments'"
                                value={prompt}
                                onChange={(e) => setPrompt(e.target.value)}
                                onKeyDown={(e) => { if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); handleGenerate(); } }}
                                rows={3}
                            />
                        </div>
                        <button
                            id="hero-generate-btn"
                            className="btn btn-primary btn-lg hero-generate-btn"
                            onClick={handleGenerate}
                            disabled={!prompt.trim()}
                        >
                            <span>Generate Website</span>
                            <span>→</span>
                        </button>
                    </div>

                    <div className="hero-stats">
                        <div className="hero-stat"><strong>10K+</strong><span>Sites Generated</span></div>
                        <div className="hero-stat-divider" />
                        <div className="hero-stat"><strong>3</strong><span>Frameworks</span></div>
                        <div className="hero-stat-divider" />
                        <div className="hero-stat"><strong>100%</strong><span>Open Source</span></div>
                    </div>
                </div>
            </section>

            {/* ── Services ── */}
            <section id="services" className="section">
                <div className="container">
                    <div className="section-header">
                        <div className="section-label">What We Offer</div>
                        <h2 className="section-title">Everything You Need to<br /><span className="gradient-text">Ship Faster</span></h2>
                        <p className="section-subtitle">From idea to deployed website in minutes, not weeks.</p>
                    </div>
                    <div className="grid-3">
                        {SERVICES.map((s, i) => (
                            <div key={i} className="card service-card" style={{ animationDelay: `${i * 0.1}s` }}>
                                <div className="service-icon">{s.icon}</div>
                                <h3 className="service-title">{s.title}</h3>
                                <p className="service-desc">{s.desc}</p>
                            </div>
                        ))}
                    </div>
                </div>
            </section>

            {/* ── Example Prompts ── */}
            <section className="section examples-section">
                <div className="container">
                    <div className="section-header">
                        <div className="section-label">Example Projects</div>
                        <h2 className="section-title">See What <span className="gradient-text">WebXpert</span> Can Build</h2>
                        <p className="section-subtitle">Click any example to instantly start generating.</p>
                    </div>
                    <div className="grid-2 examples-grid">
                        {EXAMPLE_PROMPTS.map((ex) => (
                            <div
                                key={ex.id}
                                className="card example-card"
                                onClick={() => handleExampleClick(ex)}
                                style={{ '--card-color': ex.color }}
                            >
                                <div className="example-icon" style={{ background: `${ex.color}22`, color: ex.color }}>
                                    {ex.icon}
                                </div>
                                <div className="example-content">
                                    <h3 className="example-title">{ex.title}</h3>
                                    <p className="example-prompt">"{ex.prompt}"</p>
                                    <div className="example-tags">
                                        {ex.tags.map(t => <span key={t} className="badge badge-primary">{t}</span>)}
                                    </div>
                                </div>
                                <div className="example-arrow">→</div>
                            </div>
                        ))}
                    </div>
                </div>
            </section>

            {/* ── About / Who Are We ── */}
            <section id="about" className="section about-section">
                <div className="container">
                    <div className="about-layout">
                        <div className="about-text animate-fade-up">
                            <div className="section-label">Who Are We</div>
                            <h2 className="section-title" style={{ textAlign: 'left', fontSize: '2.5rem' }}>
                                Built by Developers,<br /><span className="gradient-text">For Developers</span>
                            </h2>
                            <p className="about-desc">
                                WebXpert is an AI-powered full-stack website generator that turns your ideas into production-ready
                                code in seconds. Built on a modern stack of <strong>React.js</strong>, <strong>Django</strong>, and
                                <strong> PostgreSQL</strong>, our platform understands your requirements
                                and generates clean, maintainable, and deployable code automatically.
                            </p>
                            <p className="about-desc">
                                Whether you're prototyping quickly, learning web development, or need a jumpstart on a
                                client project — WebXpert is your AI co-developer, available 24/7.
                            </p>
                            <div className="about-stack">
                                {['React.js', 'Django', 'PostgreSQL', 'JWT Auth', 'REST API'].map(t => (
                                    <span key={t} className="about-tech-badge">{t}</span>
                                ))}
                            </div>
                        </div>
                        <div className="about-team-grid">
                            {TEAM.map((m) => (
                                <div key={m.name} className="card team-card">
                                    <div className="team-avatar">{m.avatar}</div>
                                    <div className="team-name">{m.name}</div>
                                    <div className="team-role">{m.role}</div>
                                </div>
                            ))}
                        </div>
                    </div>
                </div>
            </section>

            {/* ── Contact ── */}
            <section id="contact" className="section contact-section">
                <div className="container">
                    <div className="contact-layout">
                        <div>
                            <div className="section-label">Get In Touch</div>
                            <h2 className="section-title" style={{ textAlign: 'left', fontSize: '2.25rem' }}>
                                Let's Build Something<br /><span className="gradient-text">Amazing Together</span>
                            </h2>
                            <p className="section-subtitle" style={{ textAlign: 'left', marginLeft: 0, marginTop: '1rem' }}>
                                Have questions or feedback? We'd love to hear from you.
                            </p>
                            <div className="contact-info">
                                <div className="contact-info-item"><span>📧</span><span>hello@wexpert.io</span></div>
                                <div className="contact-info-item"><span>🌍</span><span>wexpert.io</span></div>
                                <div className="contact-info-item"><span>💬</span><span>Discord Community</span></div>
                            </div>
                        </div>
                        <div className="card contact-form-card">
                            {contactSent ? (
                                <div className="contact-success">
                                    <div className="contact-success-icon">✅</div>
                                    <h3>Message Sent!</h3>
                                    <p>We'll get back to you within 24 hours.</p>
                                </div>
                            ) : (
                                <form className="contact-form" onSubmit={handleContact}>
                                    <div className="form-group">
                                        <label className="form-label">Your Name</label>
                                        <input id="contact-name" className="form-input" type="text" placeholder="John Doe" value={contactForm.name}
                                            onChange={(e) => setContactForm(p => ({ ...p, name: e.target.value }))} required />
                                    </div>
                                    <div className="form-group">
                                        <label className="form-label">Email Address</label>
                                        <input id="contact-email" className="form-input" type="email" placeholder="you@example.com" value={contactForm.email}
                                            onChange={(e) => setContactForm(p => ({ ...p, email: e.target.value }))} required />
                                    </div>
                                    <div className="form-group">
                                        <label className="form-label">Message</label>
                                        <textarea id="contact-message" className="form-input form-textarea" placeholder="Tell us what you have in mind..." value={contactForm.message}
                                            onChange={(e) => setContactForm(p => ({ ...p, message: e.target.value }))} required />
                                    </div>
                                    <button id="contact-submit" className="btn btn-primary btn-lg w-full" type="submit">
                                        Send Message 🚀
                                    </button>
                                </form>
                            )}
                        </div>
                    </div>
                </div>
            </section>

            {/* ── Footer ── */}
            <footer className="footer">
                <div className="container">
                    <div className="footer-grid">
                        <div className="footer-brand">
                            <div className="nav-logo" style={{ marginBottom: '1rem' }}>
                                <span>⚡</span><span className="gradient-text">WebXpert</span>
                            </div>
                            <p className="footer-brand-desc">
                                AI-powered website generator. From idea to code in seconds.
                            </p>
                        </div>
                        <div>
                            <h4 className="footer-heading">Quick Links</h4>
                            <ul className="footer-links">
                                <li><button className="footer-link" onClick={() => document.getElementById('home')?.scrollIntoView({ behavior: 'smooth' })}>Home</button></li>
                                <li><button className="footer-link" onClick={() => document.getElementById('services')?.scrollIntoView({ behavior: 'smooth' })}>Services</button></li>
                                <li><button className="footer-link" onClick={() => document.getElementById('about')?.scrollIntoView({ behavior: 'smooth' })}>About</button></li>
                                <li><button className="footer-link" onClick={() => document.getElementById('contact')?.scrollIntoView({ behavior: 'smooth' })}>Contact</button></li>
                            </ul>
                        </div>
                        <div>
                            <h4 className="footer-heading">Tech Stack</h4>
                            <ul className="footer-links">
                                <li><span className="footer-link">React.js</span></li>
                                <li><span className="footer-link">Django REST Framework</span></li>
                                <li><span className="footer-link">PostgreSQL</span></li>
                                <li><span className="footer-link">JWT Auth</span></li>
                            </ul>
                        </div>
                        <div>
                            <h4 className="footer-heading">Contact</h4>
                            <ul className="footer-links">
                                <li><span className="footer-link">📧 hello@wexpert.io</span></li>
                                <li><span className="footer-link">🌍 wexpert.io</span></li>
                                <li><span className="footer-link">💬 Discord</span></li>
                            </ul>
                        </div>
                    </div>
                    <div className="footer-bottom">
                        <p>© 2026 WebXpert. Built with ⚡ and AI.</p>
                        <p>Privacy Policy · Terms of Service</p>
                    </div>
                </div>
            </footer>

            {/* Auth Modal */}
            {authOpen && (
                <AuthModal
                    initialMode={authMode}
                    onClose={() => setAuthOpen(false)}
                />
            )}
        </div>
    );
}
