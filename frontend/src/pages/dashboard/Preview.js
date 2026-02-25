import React, { useState, useEffect, useRef } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import api from '../../services/api';
import './Preview.css';

export default function Preview() {
    const { id } = useParams();
    const navigate = useNavigate();
    const [project, setProject] = useState(null);
    const [loading, setLoading] = useState(true);
    const [selectedFile, setSelectedFile] = useState(null);
    const [tab, setTab] = useState('code'); // 'code' | 'preview' | 'tree'
    const [generating, setGenerating] = useState(false);
    const [viewportMode, setViewportMode] = useState('desktop'); // 'desktop'|'tablet'|'mobile'
    const [iframeLoading, setIframeLoading] = useState(true);
    const [copied, setCopied] = useState(false);

    useEffect(() => {
        const fetchProject = async () => {
            try {
                const { data } = await api.get(`/projects/${id}/`);
                setProject(data);
                const files = data.generated_code;
                if (files && Object.keys(files).length > 0) {
                    // Prefer non-preview files in code tab
                    const codeFiles = Object.keys(files).filter(k => k !== 'preview/index.html');
                    setSelectedFile(codeFiles[0] || Object.keys(files)[0]);
                }
            } catch { navigate('/dashboard/works'); }
            finally { setLoading(false); }
        };
        fetchProject();
    }, [id, navigate]);

    const handleGenerate = async () => {
        setGenerating(true);
        try {
            await api.post(`/projects/${id}/generate/`);
            const { data } = await api.get(`/projects/${id}/`);
            setProject(data);
            const files = data.generated_code;
            if (files) {
                const codeFiles = Object.keys(files).filter(k => k !== 'preview/index.html');
                setSelectedFile(codeFiles[0] || Object.keys(files)[0]);
            }
        } catch { alert('Generation failed. Please try again.'); }
        finally { setGenerating(false); }
    };

    const handleDownload = async () => {
        try {
            const response = await api.get(`/projects/${id}/download/`, { responseType: 'blob' });
            const url = URL.createObjectURL(response.data);
            const a = document.createElement('a');
            a.href = url;
            a.download = `${project?.project_name?.replace(/ /g, '_')}.zip`;
            a.click();
            URL.revokeObjectURL(url);
        } catch { alert('Download failed. Generate the project first.'); }
    };

    const handleCopy = () => {
        if (!selectedFile || !files[selectedFile]) return;
        navigator.clipboard.writeText(files[selectedFile]);
        setCopied(true);
        setTimeout(() => setCopied(false), 1800);
    };

    if (loading) return (
        <div className="preview-loading">
            <div className="spinner" style={{ width: 40, height: 40, borderWidth: 4 }} />
            <span>Loading project…</span>
        </div>
    );

    if (!project) return null;

    const files = project.generated_code || {};
    const fileTree = buildTree(Object.keys(files));

    // Build preview HTML blob
    const previewSrc = buildPreviewSrc(files, project);

    // Viewport sizes for the iframe toggle
    const viewportWidths = { desktop: '100%', tablet: '768px', mobile: '375px' };

    return (
        <div className="preview-page">
            {/* Header */}
            <div className="preview-header">
                <div className="preview-header-left">
                    <button className="btn btn-ghost btn-sm" onClick={() => navigate('/dashboard/works')}>
                        ← Back
                    </button>
                    <div>
                        <h1 className="preview-title">{project.project_name}</h1>
                        <div className="preview-meta">
                            <span className={`badge badge-${project.status === 'done' ? 'success' : 'warning'}`}>
                                {project.status}
                            </span>
                            {project.status === 'done' && (
                                <span className="badge badge-primary" style={{ fontSize: '0.7rem' }}>
                                    ✨ AI Generated
                                </span>
                            )}
                            <span className="preview-date">Created {new Date(project.created_at).toLocaleDateString()}</span>
                        </div>
                    </div>
                </div>
                <div className="preview-header-right">
                    <button className="btn btn-outline btn-sm" onClick={handleGenerate} disabled={generating}>
                        {generating
                            ? <><span className="spinner" style={{ width: 14, height: 14 }} /> Generating…</>
                            : '🔄 Regenerate'
                        }
                    </button>
                    <button className="btn btn-primary btn-sm" onClick={handleDownload}>
                        📦 Download ZIP
                    </button>
                </div>
            </div>

            {/* Tech chips */}
            <div className="preview-tech">
                {[project.frontend, project.backend, project.database].filter(Boolean).map(t => (
                    <span key={t} className="preview-tech-chip badge badge-primary" style={{ textTransform: 'capitalize' }}>{t}</span>
                ))}
                <span className="preview-tech-chip badge badge-primary">{Object.keys(files).length} files</span>
            </div>

            {/* Tabs */}
            <div className="preview-tabs">
                <button className={`preview-tab ${tab === 'code' ? 'active' : ''}`} onClick={() => setTab('code')}>
                    📝 Code Viewer
                </button>
                <button className={`preview-tab ${tab === 'tree' ? 'active' : ''}`} onClick={() => setTab('tree')}>
                    🗂️ File Structure
                </button>
                <button className={`preview-tab ${tab === 'preview' ? 'active' : ''}`} onClick={() => { setTab('preview'); setIframeLoading(true); }}>
                    🌐 Live Preview
                </button>
            </div>

            {/* Content */}
            {Object.keys(files).length === 0 ? (
                <div className="preview-empty card">
                    <div style={{ fontSize: '3rem', marginBottom: '0.75rem' }}>🚀</div>
                    <h3>No code generated yet</h3>
                    <p style={{ color: 'var(--text-muted)', marginBottom: '1.5rem' }}>
                        Click Generate — WebXpert AI will build your website using Gemini.
                    </p>
                    <button className="btn btn-primary btn-lg" onClick={handleGenerate} disabled={generating}>
                        {generating ? 'Generating…' : '✨ Generate with AI'}
                    </button>
                </div>
            ) : (
                <>
                    {/* ── Code Viewer ─────────────────────────────────────── */}
                    {tab === 'code' && (
                        <div className="code-viewer">
                            <div className="code-sidebar">
                                <div className="code-sidebar-header">Files ({Object.keys(files).length})</div>
                                <div className="code-file-list">
                                    {Object.keys(files).map(f => (
                                        <button
                                            key={f}
                                            className={`code-file-item ${selectedFile === f ? 'active' : ''}`}
                                            onClick={() => setSelectedFile(f)}
                                        >
                                            <div style={{ display: 'flex', alignItems: 'center', gap: '0.4rem' }}>
                                                <span className="code-file-icon">{getFileIcon(f)}</span>
                                                <span className="code-file-name">{f.split('/').pop()}</span>
                                            </div>
                                            <span className="code-file-path">{f.split('/').slice(0, -1).join('/')}</span>
                                        </button>
                                    ))}
                                </div>
                            </div>
                            <div className="code-main">
                                {selectedFile && (
                                    <>
                                        <div className="code-file-header">
                                            <span>📄 {selectedFile}</span>
                                            <button className="btn btn-ghost btn-sm" onClick={handleCopy}>
                                                {copied ? '✅ Copied!' : '📋 Copy'}
                                            </button>
                                        </div>
                                        <pre className="code-block"><code>{files[selectedFile]}</code></pre>
                                    </>
                                )}
                            </div>
                        </div>
                    )}

                    {/* ── File Tree ───────────────────────────────────────── */}
                    {tab === 'tree' && (
                        <div className="card file-tree-card">
                            <h3 style={{ marginBottom: '1rem', fontWeight: 700 }}>📁 Project Structure</h3>
                            <FileTree tree={fileTree} />
                        </div>
                    )}

                    {/* ── Live Preview ─────────────────────────────────────── */}
                    {tab === 'preview' && (
                        <div className="preview-iframe-wrap card">
                            {/* Toolbar */}
                            <div className="preview-iframe-toolbar">
                                <div className="preview-iframe-url">
                                    <span className="preview-url-dot" style={{ background: '#ef4444' }} />
                                    <span className="preview-url-dot" style={{ background: '#f59e0b' }} />
                                    <span className="preview-url-dot" style={{ background: '#22c55e' }} />
                                    <span className="preview-url-bar">⚡ {project.project_name} — Live Preview</span>
                                </div>
                                <div className="preview-viewport-toggle">
                                    {['desktop', 'tablet', 'mobile'].map(m => (
                                        <button
                                            key={m}
                                            className={`viewport-btn ${viewportMode === m ? 'active' : ''}`}
                                            onClick={() => setViewportMode(m)}
                                            title={m.charAt(0).toUpperCase() + m.slice(1)}
                                        >
                                            {m === 'desktop' ? '🖥️' : m === 'tablet' ? '📱' : '📲'}
                                        </button>
                                    ))}
                                </div>
                            </div>

                            {/* iframe container */}
                            <div className="preview-iframe-container">
                                <div
                                    className="preview-iframe-inner"
                                    style={{ width: viewportWidths[viewportMode] }}
                                >
                                    {iframeLoading && (
                                        <div className="iframe-loading-overlay">
                                            <div className="spinner" style={{ width: 36, height: 36, borderWidth: 3 }} />
                                            <span>Rendering preview…</span>
                                        </div>
                                    )}
                                    {previewSrc ? (
                                        <iframe
                                            srcDoc={previewSrc}
                                            title="Website Preview"
                                            className="preview-iframe"
                                            sandbox="allow-scripts allow-same-origin"
                                            onLoad={() => setIframeLoading(false)}
                                        />
                                    ) : (
                                        <div className="preview-no-html">
                                            <div style={{ fontSize: '2.5rem', marginBottom: '0.75rem' }}>🔧</div>
                                            <h3>No HTML preview available</h3>
                                            <p>This project uses React. Download the ZIP and run <code>npm start</code> to preview.</p>
                                            <button className="btn btn-outline btn-sm" style={{ marginTop: '1rem' }} onClick={handleDownload}>
                                                📦 Download ZIP
                                            </button>
                                        </div>
                                    )}
                                </div>
                            </div>
                        </div>
                    )}
                </>
            )}
        </div>
    );
}

// ── Build preview HTML blob ───────────────────────────────────────────────────

// This script is injected into every preview HTML to prevent link navigation
// inside the iframe (which would load React router and show the dashboard).
const PREVIEW_LINK_BLOCKER = `
<script>
(function() {
  // Intercept ALL clicks on anchor tags — prevent navigation
  document.addEventListener('click', function(e) {
    var el = e.target.closest('a[href]');
    if (el) {
      e.preventDefault();
      e.stopPropagation();
      // Visual feedback: briefly highlight the clicked link
      el.style.outline = '2px solid rgba(99,102,241,0.8)';
      el.style.outlineOffset = '3px';
      setTimeout(function() { el.style.outline = ''; el.style.outlineOffset = ''; }, 600);
    }
  }, true);
  // Intercept ALL form submits too
  document.addEventListener('submit', function(e) { e.preventDefault(); }, true);
})();
<\/script>`;

function injectLinkBlocker(html) {
    if (!html) return html;
    // Inject before </body> if it exists, otherwise append
    if (html.includes('</body>')) {
        return html.replace('</body>', PREVIEW_LINK_BLOCKER + '</body>');
    }
    return html + PREVIEW_LINK_BLOCKER;
}

function buildPreviewSrc(files, project) {
    // 1. Prefer the dedicated self-contained preview file (from Gemini or skeleton)
    if (files['preview/index.html']) {
        return injectLinkBlocker(files['preview/index.html']);
    }

    // 2. HTML project — find home.html and inline style.css
    const htmlKeys = Object.keys(files).filter(k => k.endsWith('.html') && k.startsWith('frontend/'));
    const homePage = htmlKeys.find(k => k.includes('home')) || htmlKeys[0];
    const cssKey = Object.keys(files).find(k => k.endsWith('style.css'));
    const jsKey = Object.keys(files).find(k => k.endsWith('app.js'));

    if (homePage) {
        let html = files[homePage] || '';
        // Inline CSS
        if (cssKey && files[cssKey]) {
            html = html.replace(
                /<link[^>]+stylesheet[^>]+>/gi,
                `<style>${files[cssKey]}</style>`
            );
        }
        // Inline JS
        if (jsKey && files[jsKey]) {
            html = html.replace(
                /<script[^>]+src="app\.js"[^>]*><\/script>/gi,
                `<script>${files[jsKey]}</script>`
            );
        }
        if (html.trim()) return injectLinkBlocker(html);
    }

    // 3. React project — no iframe preview possible
    return null;
}

// ── Helpers ───────────────────────────────────────────────────────────────────

function getFileIcon(filename) {
    const ext = filename.split('.').pop()?.toLowerCase();
    const map = {
        js: '🟨', jsx: '⚛️', ts: '🔷', tsx: '⚛️',
        py: '🐍', html: '🌐', css: '🎨',
        json: '📋', md: '📝', txt: '📄', env: '🔑',
    };
    return map[ext] || '📄';
}

function buildTree(paths) {
    const tree = {};
    for (const path of paths) {
        const parts = path.split('/');
        let node = tree;
        for (const part of parts) {
            if (!node[part]) node[part] = {};
            node = node[part];
        }
    }
    return tree;
}

function FileTree({ tree, depth = 0 }) {
    return (
        <div style={{ paddingLeft: depth > 0 ? '1.25rem' : 0 }}>
            {Object.keys(tree).map(key => {
                const isFile = Object.keys(tree[key]).length === 0;
                return (
                    <div key={key}>
                        <div className={`tree-item ${isFile ? 'tree-file' : 'tree-dir'}`} style={{ paddingLeft: `${depth * 0.5}rem` }}>
                            <span className="tree-icon">{isFile ? getFileIcon(key) : '📁'}</span>
                            <span className="tree-name">{key}</span>
                        </div>
                        {!isFile && <FileTree tree={tree[key]} depth={depth + 1} />}
                    </div>
                );
            })}
        </div>
    );
}
