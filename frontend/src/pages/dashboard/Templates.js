import React from 'react';
import './Templates.css';

const TEMPLATES = [
    {
        id: 'ecommerce',
        name: 'E-Commerce Store',
        desc: 'Full online store with product listings, cart, checkout, and order management.',
        icon: '🛍️',
        color: '#6366f1',
        tags: ['React', 'Django', 'PostgreSQL'],
        prompt: 'Build a modern e-commerce store with product catalog, shopping cart, user authentication, and order management system.',
    },
    {
        id: 'portfolio',
        name: 'Developer Portfolio',
        desc: 'Stunning personal portfolio with projects, skills, blog, and contact form.',
        icon: '💼',
        color: '#06b6d4',
        tags: ['React', 'Node.js'],
        prompt: 'Create a modern developer portfolio with hero section, skills, project showcase, blog, and contact form.',
    },
    {
        id: 'blog',
        name: 'Blog Platform',
        desc: 'Full-featured blog with categories, comments, rich editor, and admin panel.',
        icon: '✍️',
        color: '#f472b6',
        tags: ['Next.js', 'Django', 'PostgreSQL'],
        prompt: 'Build a blog platform with post editor, categories, tags, comments system, SEO optimization, and admin dashboard.',
    },
    {
        id: 'saas',
        name: 'SaaS Dashboard',
        desc: 'Analytics dashboard with user management, billing, charts, and settings.',
        icon: '📊',
        color: '#10b981',
        tags: ['React', 'Node.js', 'PostgreSQL'],
        prompt: 'Create a SaaS dashboard with analytics charts, user management, subscription billing, and settings panel.',
    },
    {
        id: 'landing',
        name: 'Landing Page',
        desc: 'High-converting landing page with hero, features, pricing, and CTA sections.',
        icon: '🚀',
        color: '#f59e0b',
        tags: ['HTML/CSS', 'React'],
        prompt: 'Build a high-converting SaaS landing page with hero, features, testimonials, pricing table, and email signup.',
    },
    {
        id: 'restaurant',
        name: 'Restaurant Site',
        desc: 'Restaurant website with menu, reservations, gallery, and contact.',
        icon: '🍽️',
        color: '#ef4444',
        tags: ['React', 'Django'],
        prompt: 'Create a restaurant website with digital menu, online reservation system, photo gallery, and contact page.',
    },
];

export default function Templates({ onNewProject }) {
    const handleSelect = (template) => {
        // Pass the prompt to the parent's createProject handler
        if (typeof onNewProject === 'function') onNewProject(template.prompt);
    };

    return (
        <div className="templates-page">
            <div className="dash-page-header">
                <div>
                    <h1 className="dash-page-title">Templates</h1>
                    <p className="dash-page-subtitle">Start with a pre-built template and customise.</p>
                </div>
            </div>

            <div className="templates-grid">
                {TEMPLATES.map((t) => (
                    <div key={t.id} className="template-card card" style={{ '--t-color': t.color }}>
                        <div className="template-preview" style={{ background: `linear-gradient(135deg, ${t.color}15, ${t.color}08)`, borderBottom: `2px solid ${t.color}30` }}>
                            <div className="template-icon" style={{ background: `${t.color}20`, color: t.color }}>
                                {t.icon}
                            </div>
                        </div>
                        <div className="template-body">
                            <h3 className="template-name">{t.name}</h3>
                            <p className="template-desc">{t.desc}</p>
                            <div className="template-tags">
                                {t.tags.map(tag => (
                                    <span key={tag} className="badge badge-primary">{tag}</span>
                                ))}
                            </div>
                            <button
                                id={`template-${t.id}`}
                                className="btn btn-primary w-full"
                                style={{ marginTop: '0.75rem', background: `linear-gradient(135deg, ${t.color}, ${t.color}cc)` }}
                                onClick={() => handleSelect(t)}
                            >
                                Use Template →
                            </button>
                        </div>
                    </div>
                ))}
            </div>
        </div>
    );
}
