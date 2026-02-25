import React, { useState } from 'react';
import api from '../services/api';
import './CreateProjectModal.css';

const STEPS = ['Prompt', 'Project Name', 'Tech Stack', 'Generating', 'Done'];

const QUICK_PROMPTS = [
    { label: '🛒 E-Commerce Store', value: 'Build a modern e-commerce store with product listings, shopping cart, user authentication, checkout with Stripe, order tracking, and admin dashboard.' },
    { label: '🎨 Portfolio', value: 'Create a stunning portfolio website for a creative designer/developer with projects showcase, about me, skills section, blog, and contact form.' },
    { label: '📝 Blog Platform', value: 'Build a modern blog platform with article listings, categories, tags, author profiles, comments, newsletter subscription, and an admin panel.' },
    { label: '📊 SaaS Dashboard', value: 'Create a SaaS analytics dashboard with user authentication, data charts, team management, billing & pricing plans, API keys, and settings.' },
    { label: '🍕 Restaurant', value: 'Build a beautiful restaurant website with menu, online reservations, gallery, chef profiles, reviews, and food delivery ordering system.' },
    { label: '🏥 Healthcare', value: 'Create a healthcare platform with doctor profiles, appointment booking, patient dashboard, telemedicine, medical records, and pharmacy.' },
];

const FRONTENDS = [
    { id: 'react', label: 'React', icon: '⚛️', desc: 'Component-based UI library' },
    { id: 'html', label: 'HTML/CSS', icon: '🌐', desc: 'Pure static web pages' },
    { id: 'nextjs', label: 'Next.js', icon: '▲', desc: 'React + SSR + file routing' },
];
const BACKENDS = [
    { id: 'django', label: 'Django', icon: '🐍', desc: 'Python · batteries included' },
    { id: 'nodejs', label: 'Node.js', icon: '🟢', desc: 'JavaScript server runtime' },
];
const DATABASES = [
    { id: 'postgresql', label: 'PostgreSQL', icon: '🐘', desc: 'Robust relational DB' },
    { id: 'mysql', label: 'MySQL', icon: '🐬', desc: 'Fast & widely used relational DB' },
];

const GENERATION_STEPS = [
    { label: 'Analyzing your prompt & detecting project type…', icon: '🤖' },
    { label: 'Generating frontend HTML/CSS with AI…', icon: '🎨' },
    { label: 'Building backend API structure…', icon: '🐍' },
    { label: 'Creating database models & schemas…', icon: '🗄️' },
    { label: 'Compiling & packaging all files…', icon: '📦' },
];

export default function CreateProjectModal({ initialPrompt = '', onClose, onCreated }) {
    const [step, setStep] = useState(0);
    const [prompt, setPrompt] = useState(initialPrompt);
    const [projectName, setProjectName] = useState('');
    const [pages, setPages] = useState(['home', 'about', 'contact', 'auth']);
    const [newPage, setNewPage] = useState('');
    const [frontend, setFrontend] = useState('react');
    const [backend, setBackend] = useState('django');
    const [database, setDatabase] = useState('postgresql');
    const [generatingStep, setGeneratingStep] = useState(0);
    const [project, setProject] = useState(null);
    const [error, setError] = useState('');

    // NEW: AI suggestion state
    const [suggestingPages, setSuggestingPages] = useState(false);
    const [suggestError, setSuggestError] = useState('');
    const [aiSource, setAiSource] = useState(''); // 'ml' or 'fallback'

    // Step 0 → AI suggest → Step 1
    const handlePromptNext = async () => {
        if (!prompt.trim()) return;
        setSuggestingPages(true);
        setSuggestError('');

        try {
            const { data } = await api.post('/suggest-pages/', { prompt });
            setPages(data.pages || ['home', 'about', 'contact', 'auth']);
            setAiSource(data.source || 'ml');
        } catch (e) {
            // Fallback silently on network error
            setPages(['home', 'about', 'contact', 'auth']);
            setSuggestError('Could not reach AI. Showing default pages.');
            setAiSource('fallback');
        } finally {
            setSuggestingPages(false);
            setStep(1);
        }
    };

    // Step 1 → 2
    const handleNameNext = (e) => {
        e.preventDefault();
        if (!projectName.trim()) return;
        setStep(2);
    };

    const togglePage = (page) => {
        setPages(prev => prev.includes(page) ? prev.filter(p => p !== page) : [...prev, page]);
    };
    const addPage = () => {
        const p = newPage.trim().toLowerCase();
        if (p && !pages.includes(p)) { setPages(prev => [...prev, p]); setNewPage(''); }
    };

    // Step 2 → 3: Create + generate
    const handleGenerate = async () => {
        const allSelected = frontend && backend && database;
        if (!allSelected) return;
        setStep(3); setError('');

        const fakeAnimate = async () => {
            for (let i = 0; i < GENERATION_STEPS.length; i++) {
                setGeneratingStep(i);
                await new Promise(r => setTimeout(r, 900));
            }
        };

        try {
            const { data: created } = await api.post('/projects/', {
                project_name: projectName,
                prompt,
                pages,
                frontend,
                backend,
                database,
            });

            await Promise.all([
                fakeAnimate(),
                api.post(`/projects/${created.id}/generate/`),
            ]);

            const { data: full } = await api.get(`/projects/${created.id}/`);
            setProject(full);
            setStep(4);
            onCreated?.();
        } catch (e) {
            setError(e.response?.data?.error || 'Generation failed. Please try again.');
            setStep(2);
        }
    };

    const handleDownload = async () => {
        if (!project) return;
        try {
            const response = await api.get(`/projects/${project.id}/download/`, { responseType: 'blob' });
            const url = URL.createObjectURL(response.data);
            const a = document.createElement('a');
            a.href = url;
            a.download = `${project.project_name.replace(' ', '_')}.zip`;
            a.click();
            URL.revokeObjectURL(url);
        } catch { alert('Download failed.'); }
    };

    return (
        <div className="cpm-overlay" onClick={(e) => e.target === e.currentTarget && onClose()}>
            <div className="cpm-box animate-fade-up">
                <button className="modal-close" onClick={onClose} aria-label="Close">✕</button>

                {/* Progress Bar */}
                {step < 4 && !suggestingPages && (
                    <div className="cpm-progress">
                        {STEPS.slice(0, 4).map((s, i) => (
                            <div key={s} className={`cpm-step ${i <= step ? 'active' : ''} ${i < step ? 'done' : ''}`}>
                                <div className="cpm-step-dot">{i < step ? '✓' : i + 1}</div>
                                <div className="cpm-step-label">{s}</div>
                            </div>
                        ))}
                    </div>
                )}

                {/* ── AI Thinking Overlay ── */}
                {suggestingPages && (
                    <div className="cpm-content cpm-ai-thinking">
                        <div className="ai-brain-icon">🧠</div>
                        <h2>AI is analyzing your prompt…</h2>
                        <p className="cpm-sub">Our ML model is figuring out the perfect pages for your project.</p>
                        <div className="ai-dots">
                            <span></span><span></span><span></span>
                        </div>
                        <div className="ai-thinking-steps">
                            <div className="ai-ts active">🔍 Reading & understanding your description</div>
                            <div className="ai-ts">🏗️ Detecting project type &amp; architecture</div>
                            <div className="ai-ts">📐 Predicting required pages</div>
                            <div className="ai-ts">✅ Preparing your customized page list</div>
                        </div>
                    </div>
                )}

                {/* ── Step 0: Prompt ── */}
                {step === 0 && !suggestingPages && (
                    <div className="cpm-content">
                        <div className="cpm-step-header">
                            <span className="cpm-step-icon">💡</span>
                            <div>
                                <h2>What do you want to build?</h2>
                                <p className="cpm-sub">Describe your idea in detail — the more specific, the better the AI result.</p>
                            </div>
                        </div>
                        <div className="prompt-editor-wrap">
                            <textarea
                                id="create-prompt"
                                className="form-input form-textarea prompt-editor"
                                placeholder="e.g. Build a modern e-commerce store for handmade jewelry with product listings, shopping cart, Stripe payments, vendor profiles, and a customer dashboard..."
                                value={prompt}
                                onChange={e => setPrompt(e.target.value)}
                                rows={7}
                                autoFocus
                            />
                            <div className="prompt-char-count">{prompt.length} chars</div>
                        </div>
                        <div>
                            <div className="quick-prompts-label">✨ Quick start templates</div>
                            <div className="quick-prompts">
                                {QUICK_PROMPTS.map(q => (
                                    <button key={q.label} className={`quick-prompt-btn ${prompt === q.value ? 'selected' : ''}`} onClick={() => setPrompt(q.value)}>{q.label}</button>
                                ))}
                            </div>
                        </div>
                        <div className="ai-hint">
                            <span className="ai-hint-icon">🤖</span>
                            <span>AI will automatically detect your project type and suggest the perfect pages</span>
                        </div>
                        <div className="cpm-footer">
                            <button className="btn btn-ghost" onClick={onClose}>Cancel</button>
                            <button id="cpm-next-0" className="btn btn-primary btn-lg" onClick={handlePromptNext} disabled={!prompt.trim()}>
                                Analyze with AI →
                            </button>
                        </div>
                    </div>
                )}

                {/* ── Step 1: Project Name & Pages ── */}
                {step === 1 && !suggestingPages && (
                    <div className="cpm-content">
                        <h2>Name Your Project</h2>
                        <p className="cpm-sub">Choose a name and review the AI-suggested pages.</p>
                        <form onSubmit={handleNameNext}>
                            <div className="form-group" style={{ marginBottom: '1.5rem' }}>
                                <label className="form-label">Project Name</label>
                                <input id="create-name" className="form-input" type="text"
                                    placeholder="My Awesome Website" value={projectName}
                                    onChange={e => setProjectName(e.target.value)} required autoFocus />
                            </div>

                            <div className="form-group">
                                <div className="pages-header">
                                    <label className="form-label">Pages to Generate</label>
                                    <span className={`ai-badge ${aiSource === 'ml' ? 'ai-badge-ml' : 'ai-badge-fallback'}`}>
                                        {aiSource === 'ml' ? '🤖 AI Suggested' : '📋 Default'}
                                    </span>
                                </div>
                                {suggestError && (
                                    <div className="ai-warn">{suggestError}</div>
                                )}
                                <p className="pages-hint">These pages were selected by our ML model. Add or remove as needed.</p>
                                <div className="pages-list">
                                    {pages.map(p => (
                                        <div key={p} className="page-tag">
                                            <span>{p}</span>
                                            <button type="button" onClick={() => togglePage(p)} className="page-remove">✕</button>
                                        </div>
                                    ))}
                                </div>
                                <div className="page-add-row">
                                    <input className="form-input" placeholder="Add page (e.g. gallery)" value={newPage}
                                        onChange={e => setNewPage(e.target.value)}
                                        onKeyDown={e => e.key === 'Enter' && (e.preventDefault(), addPage())} />
                                    <button type="button" className="btn btn-outline btn-sm" onClick={addPage}>+ Add</button>
                                </div>
                            </div>

                            <div className="cpm-footer">
                                <button type="button" className="btn btn-ghost" onClick={() => setStep(0)}>← Back</button>
                                <button id="cpm-next-1" className="btn btn-primary btn-lg" type="submit" disabled={!projectName.trim()}>
                                    Next →
                                </button>
                            </div>
                        </form>
                    </div>
                )}

                {/* ── Step 2: Tech Stack ── */}
                {step === 2 && (
                    <div className="cpm-content">
                        <h2>Choose Your Tech Stack</h2>
                        <p className="cpm-sub">Select the technologies for your generated project.</p>

                        {error && <div className="alert alert-error" style={{ marginBottom: '1rem' }}>{error}</div>}

                        <div className="tech-section">
                            <div className="tech-section-label">🖥️ Frontend</div>
                            <div className="tech-options">
                                {FRONTENDS.map(f => (
                                    <button key={f.id} className={`tech-option ${frontend === f.id ? 'selected' : ''}`}
                                        onClick={() => setFrontend(f.id)}>
                                        <span className="tech-option-icon">{f.icon}</span>
                                        <span className="tech-option-label">{f.label}</span>
                                        <span className="tech-option-desc">{f.desc}</span>
                                        {frontend === f.id && <span className="tech-check">✓</span>}
                                    </button>
                                ))}
                            </div>
                        </div>

                        <div className="tech-section">
                            <div className="tech-section-label">⚙️ Backend</div>
                            <div className="tech-options">
                                {BACKENDS.map(b => (
                                    <button key={b.id} className={`tech-option ${backend === b.id ? 'selected' : ''}`}
                                        onClick={() => setBackend(b.id)}>
                                        <span className="tech-option-icon">{b.icon}</span>
                                        <span className="tech-option-label">{b.label}</span>
                                        <span className="tech-option-desc">{b.desc}</span>
                                        {backend === b.id && <span className="tech-check">✓</span>}
                                    </button>
                                ))}
                            </div>
                        </div>

                        <div className="tech-section">
                            <div className="tech-section-label">🗄️ Database</div>
                            <div className="tech-options">
                                {DATABASES.map(d => (
                                    <button key={d.id} className={`tech-option ${database === d.id ? 'selected' : ''}`}
                                        onClick={() => setDatabase(d.id)}>
                                        <span className="tech-option-icon">{d.icon}</span>
                                        <span className="tech-option-label">{d.label}</span>
                                        <span className="tech-option-desc">{d.desc}</span>
                                        {database === d.id && <span className="tech-check">✓</span>}
                                    </button>
                                ))}
                            </div>
                        </div>

                        <div className="cpm-footer">
                            <button className="btn btn-ghost" onClick={() => setStep(1)}>← Back</button>
                            <button id="cpm-generate-btn" className="btn btn-primary btn-lg" onClick={handleGenerate}>
                                🚀 Generate Project
                            </button>
                        </div>
                    </div>
                )}

                {/* ── Step 3: Generating ── */}
                {step === 3 && (
                    <div className="cpm-content cpm-generating">
                        <div className="gen-logo">⚡</div>
                        <h2>Generating Your Website</h2>
                        <p className="cpm-sub">AI is crafting your custom project…</p>
                        <div className="gen-steps">
                            {GENERATION_STEPS.map((gs, i) => (
                                <div key={i} className={`gen-step ${i <= generatingStep ? 'active' : ''} ${i < generatingStep ? 'done' : ''}`}>
                                    <div className="gen-step-icon">
                                        {i < generatingStep ? '✅' : i === generatingStep ? <span className="spinner" /> : gs.icon}
                                    </div>
                                    <span>{gs.label}</span>
                                </div>
                            ))}
                        </div>
                        <div className="gen-bar">
                            <div className="gen-bar-fill" style={{ width: `${((generatingStep + 1) / GENERATION_STEPS.length) * 100}%` }} />
                        </div>
                    </div>
                )}

                {/* ── Step 4: Done ── */}
                {step === 4 && project && (
                    <div className="cpm-content cpm-done">
                        <div className="done-icon">🎉</div>
                        <h2>Your Website is Ready!</h2>
                        <p className="cpm-sub">
                            <strong>{project.project_name}</strong> has been generated with {project.generated_code ? Object.keys(project.generated_code).length : 0} files.
                        </p>

                        <div className="done-summary">
                            <div className="done-stat"><span>Frontend</span><strong style={{ textTransform: 'capitalize' }}>{project.frontend}</strong></div>
                            <div className="done-stat"><span>Backend</span><strong style={{ textTransform: 'capitalize' }}>{project.backend}</strong></div>
                            <div className="done-stat"><span>Database</span><strong style={{ textTransform: 'capitalize' }}>{project.database}</strong></div>
                        </div>

                        <div className="done-actions">
                            <a href={`/dashboard/preview/${project.id}`} className="btn btn-primary btn-lg">
                                👁 View Project
                            </a>
                            <button className="btn btn-outline btn-lg" onClick={handleDownload}>
                                📦 Download ZIP
                            </button>
                            <button className="btn btn-ghost btn-lg" onClick={() => { setStep(2); setError(''); }}>
                                🔄 Regenerate
                            </button>
                        </div>
                        <button className="btn btn-ghost" onClick={onClose} style={{ marginTop: '0.5rem' }}>
                            Close
                        </button>
                    </div>
                )}
            </div>
        </div>
    );
}
