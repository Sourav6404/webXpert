import React from 'react';
import { useNavigate } from 'react-router-dom';
import api from '../../services/api';
import './Works.css';

const statusColor = { done: 'success', generating: 'warning', error: 'danger', draft: 'primary' };

export default function Works({ projects = [], onNewProject, onRefresh }) {
    const navigate = useNavigate();

    const handleDelete = async (e, id) => {
        e.stopPropagation();
        if (!window.confirm('Delete this project?')) return;
        try {
            await api.delete(`/projects/${id}/`);
            onRefresh?.();
        } catch (e) { alert('Failed to delete.'); }
    };

    const handleOpen = (p) => navigate(`/dashboard/preview/${p.id}`);

    return (
        <div className="works-page">
            <div className="dash-page-header">
                <div>
                    <h1 className="dash-page-title">Works</h1>
                    <p className="dash-page-subtitle">{projects.length} project{projects.length !== 1 ? 's' : ''}</p>
                </div>
                <button id="works-create-btn" className="btn btn-primary" onClick={onNewProject}>
                    + Create New Website
                </button>
            </div>

            {projects.length === 0 ? (
                <div className="works-empty card">
                    <div style={{ fontSize: '4rem' }}>🚀</div>
                    <h2>No projects yet</h2>
                    <p>Create your first AI-generated website!</p>
                    <button className="btn btn-primary btn-lg" onClick={onNewProject}>
                        + Create New Website
                    </button>
                </div>
            ) : (
                <div className="works-grid">
                    {projects.map((p) => (
                        <div key={p.id} className="work-card card" onClick={() => handleOpen(p)}>
                            {/* Preview Thumbnail */}
                            <div className="work-preview">
                                <div className="work-preview-content">
                                    <span className="work-preview-icon">🌐</span>
                                    <span className="work-preview-name">{p.project_name}</span>
                                </div>
                            </div>

                            {/* Info */}
                            <div className="work-info">
                                <div className="work-header">
                                    <h3 className="work-title">{p.project_name}</h3>
                                    <span className={`badge badge-${statusColor[p.status] || 'primary'}`}>{p.status}</span>
                                </div>
                                <p className="work-prompt">{p.prompt}</p>

                                <div className="work-tech">
                                    {[p.frontend, p.backend, p.database].filter(Boolean).map(t => (
                                        <span key={t} className="work-tech-tag">{t}</span>
                                    ))}
                                </div>

                                <div className="work-meta">
                                    <span>📅 {new Date(p.created_at).toLocaleDateString()}</span>
                                    <span>👁 {new Date(p.last_viewed).toLocaleDateString()}</span>
                                </div>

                                <div className="work-actions">
                                    <button
                                        className="btn btn-primary btn-sm"
                                        onClick={(e) => { e.stopPropagation(); handleOpen(p); }}
                                    >
                                        Open →
                                    </button>
                                    <button
                                        className="btn btn-ghost btn-sm"
                                        onClick={(e) => handleDelete(e, p.id)}
                                        style={{ color: 'var(--danger)' }}
                                    >
                                        🗑 Delete
                                    </button>
                                </div>
                            </div>
                        </div>
                    ))}
                </div>
            )}
        </div>
    );
}
