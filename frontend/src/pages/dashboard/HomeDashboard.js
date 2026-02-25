import React from 'react';
import { useNavigate } from 'react-router-dom';
import { AreaChart, Area, XAxis, YAxis, Tooltip, ResponsiveContainer } from 'recharts';
import './HomeDashboard.css';

const StatCard = ({ icon, label, value, color }) => (
    <div className="stat-card card" style={{ '--stat-color': color }}>
        <div className="stat-icon" style={{ background: `${color}22`, color }}>
            {icon}
        </div>
        <div className="stat-info">
            <div className="stat-value">{value ?? '—'}</div>
            <div className="stat-label">{label}</div>
        </div>
    </div>
);

export default function HomeDashboard({ projects = [], analytics, onNewProject }) {
    const navigate = useNavigate();

    const chartData = analytics?.chart_data?.length > 0
        ? analytics.chart_data
        : Array.from({ length: 6 }, (_, i) => ({
            month: ['Sep', 'Oct', 'Nov', 'Dec', 'Jan', 'Feb'][i],
            count: Math.floor(Math.random() * 8),
        }));

    const recent = [...projects].slice(0, 5);

    return (
        <div className="home-dashboard">
            {/* Page Header */}
            <div className="dash-page-header">
                <div>
                    <h1 className="dash-page-title">Dashboard</h1>
                    <p className="dash-page-subtitle">Welcome back! Here's what's happening.</p>
                </div>
                <button id="dash-new-project" className="btn btn-primary" onClick={onNewProject}>
                    + New Website
                </button>
            </div>

            {/* Analytics Cards */}
            <div className="stats-grid">
                <StatCard icon="🌐" label="Total Websites" value={analytics?.total_websites ?? projects.length} color="#6366f1" />
                <StatCard icon="📁" label="Total Projects" value={analytics?.total_projects ?? projects.length} color="#06b6d4" />
                <StatCard icon="✅" label="Completed" value={analytics?.done_count ?? 0} color="#10b981" />
                <StatCard icon="👥" label="Team Members" value={0} color="#f472b6" />
            </div>

            {/* Activity Chart */}
            <div className="card chart-card">
                <div className="chart-header">
                    <h3>Activity Overview</h3>
                    <span className="badge badge-primary">Last 6 months</span>
                </div>
                <ResponsiveContainer width="100%" height={220}>
                    <AreaChart data={chartData} margin={{ top: 10, right: 10, left: -20, bottom: 0 }}>
                        <defs>
                            <linearGradient id="colorCount" x1="0" y1="0" x2="0" y2="1">
                                <stop offset="5%" stopColor="#6366f1" stopOpacity={0.3} />
                                <stop offset="95%" stopColor="#6366f1" stopOpacity={0} />
                            </linearGradient>
                        </defs>
                        <XAxis dataKey="month" tick={{ fill: '#64748b', fontSize: 12 }} axisLine={false} tickLine={false} />
                        <YAxis tick={{ fill: '#64748b', fontSize: 12 }} axisLine={false} tickLine={false} allowDecimals={false} />
                        <Tooltip
                            contentStyle={{ background: '#16161f', border: '1px solid rgba(255,255,255,0.08)', borderRadius: 8, color: '#f1f5f9' }}
                            cursor={{ stroke: '#6366f1', strokeWidth: 1, strokeDasharray: '4 4' }}
                        />
                        <Area type="monotone" dataKey="count" stroke="#6366f1" strokeWidth={2} fill="url(#colorCount)" />
                    </AreaChart>
                </ResponsiveContainer>
            </div>

            <div className="home-bottom-grid">
                {/* Recent Files */}
                <div className="card files-card">
                    <div className="card-header">
                        <h3>Recent Projects</h3>
                        <button className="btn btn-ghost btn-sm" onClick={() => navigate('/dashboard/works')}>View All →</button>
                    </div>
                    {recent.length === 0 ? (
                        <div className="empty-state">
                            <div className="empty-icon">📁</div>
                            <p>No projects yet.</p>
                            <button className="btn btn-primary btn-sm" onClick={onNewProject}>Create First Project</button>
                        </div>
                    ) : (
                        <div className="files-list">
                            <div className="files-header-row">
                                <span>Name</span><span>Created</span><span>Status</span><span></span>
                            </div>
                            {recent.map((p) => (
                                <div key={p.id} className="file-row" onClick={() => navigate(`/dashboard/preview/${p.id}`)}>
                                    <div className="file-name">
                                        <span className="file-icon">🌐</span>
                                        <span>{p.project_name}</span>
                                    </div>
                                    <span className="file-date">{new Date(p.created_at).toLocaleDateString()}</span>
                                    <span className={`badge badge-${p.status === 'done' ? 'success' : p.status === 'error' ? 'danger' : 'warning'}`}>
                                        {p.status}
                                    </span>
                                    <span className="file-arrow">→</span>
                                </div>
                            ))}
                        </div>
                    )}
                </div>

                {/* Team Section */}
                <div className="card team-section-card">
                    <div className="card-header">
                        <h3>Team</h3>
                        <button className="btn btn-primary btn-sm">+ Add Member</button>
                    </div>
                    <div className="empty-state">
                        <div className="empty-icon">👥</div>
                        <p>No team members yet.</p>
                        <p style={{ fontSize: '0.8rem', color: 'var(--text-muted)' }}>
                            Add collaborators to work on projects together.
                        </p>
                    </div>
                </div>
            </div>
        </div>
    );
}
