import React, { useState, useEffect, useCallback } from 'react';
import { Routes, Route, NavLink, useNavigate, useLocation } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import api from '../services/api';
import HomeDashboard from './dashboard/HomeDashboard';
import Works from './dashboard/Works';
import Templates from './dashboard/Templates';
import Profile from './dashboard/Profile';
import Settings from './dashboard/Settings';
import Preview from './dashboard/Preview';
import CreateProjectModal from '../components/CreateProjectModal';
import './Dashboard.css';

const NAV_ITEMS = [
    { to: '/dashboard', label: 'Home', icon: '🏠', end: true },
    { to: '/dashboard/works', label: 'Works', icon: '🗂️' },
    { to: '/dashboard/templates', label: 'Templates', icon: '🎨' },
    { to: '/dashboard/profile', label: 'Profile', icon: '👤' },
    { to: '/dashboard/settings', label: 'Settings', icon: '⚙️' },
];

export default function Dashboard() {
    const { user, logout } = useAuth();
    const navigate = useNavigate();
    const location = useLocation();
    const [projects, setProjects] = useState([]);
    const [search, setSearch] = useState('');
    const [showCreate, setShowCreate] = useState(false);
    const [createPrompt, setCreatePrompt] = useState('');
    const [sidebarOpen, setSidebarOpen] = useState(false);
    const [userDropdown, setUserDropdown] = useState(false);
    const [analytics, setAnalytics] = useState(null);

    const fetchProjects = useCallback(async (q = '') => {
        try {
            const params = q ? { search: q } : {};
            const { data } = await api.get('/projects/', { params });
            setProjects(data.results || data);
        } catch (e) { console.error(e); }
    }, []);

    const fetchAnalytics = useCallback(async () => {
        try {
            const { data } = await api.get('/analytics/');
            setAnalytics(data);
        } catch (e) { console.error(e); }
    }, []);

    useEffect(() => {
        fetchProjects();
        fetchAnalytics();
    }, [fetchProjects, fetchAnalytics]);

    useEffect(() => {
        // If navigation came with a prompt (from landing page)
        if (location.state?.prompt) {
            setCreatePrompt(location.state.prompt);
            setShowCreate(true);
        }
    }, [location.state]);

    const handleSearch = (e) => {
        setSearch(e.target.value);
        fetchProjects(e.target.value);
    };

    const handleProjectCreated = () => {
        fetchProjects();
        fetchAnalytics();
    };

    const handleLogout = () => {
        logout();
        navigate('/');
    };

    return (
        <div className="dashboard-layout">
            {/* ── Sidebar ── */}
            <aside className={`sidebar ${sidebarOpen ? 'open' : ''}`}>
                <div className="sidebar-logo">
                    <span>⚡</span>
                    <span className="gradient-text">WebXpert</span>
                </div>

                <nav className="sidebar-nav">
                    {NAV_ITEMS.map((item) => (
                        <NavLink
                            key={item.to}
                            to={item.to}
                            end={item.end}
                            className={({ isActive }) => `sidebar-link ${isActive ? 'active' : ''}`}
                            onClick={() => setSidebarOpen(false)}
                        >
                            <span className="sidebar-icon">{item.icon}</span>
                            <span>{item.label}</span>
                        </NavLink>
                    ))}
                </nav>

                <div className="sidebar-bottom">
                    <div className="sidebar-user">
                        <div className="sidebar-avatar">{user?.name?.[0]?.toUpperCase() || '?'}</div>
                        <div className="sidebar-user-info">
                            <div className="sidebar-user-name">{user?.name}</div>
                            <div className="sidebar-user-email">{user?.email}</div>
                        </div>
                    </div>
                    <button className="sidebar-logout" onClick={handleLogout} id="sidebar-logout">
                        <span>🚪</span> Logout
                    </button>
                </div>
            </aside>

            {/* Sidebar overlay for mobile */}
            {sidebarOpen && <div className="sidebar-overlay" onClick={() => setSidebarOpen(false)} />}

            {/* ── Main Area ── */}
            <div className="dashboard-main">
                {/* Top Navbar */}
                <header className="dash-navbar">
                    <button className="dash-menu-btn" onClick={() => setSidebarOpen(!sidebarOpen)} aria-label="Toggle menu">
                        ☰
                    </button>

                    <div className="dash-search-wrap">
                        <span className="dash-search-icon">🔍</span>
                        <input
                            id="dash-search"
                            className="dash-search"
                            type="text"
                            placeholder="Search your projects..."
                            value={search}
                            onChange={handleSearch}
                        />
                    </div>

                    <div className="dash-navbar-right">
                        <button
                            id="dash-create-btn"
                            className="btn btn-primary btn-sm"
                            onClick={() => setShowCreate(true)}
                            title="Create New Website"
                        >
                            <span style={{ fontSize: '1.1rem', fontWeight: 900 }}>+</span>
                            <span>New Website</span>
                        </button>

                        <div className="dash-user-menu" tabIndex={0} onBlur={() => setTimeout(() => setUserDropdown(false), 150)}>
                            <button
                                className="dash-user-btn"
                                onClick={() => setUserDropdown(!userDropdown)}
                                id="dash-user-btn"
                            >
                                <div className="dash-user-avatar">
                                    {user?.name?.[0]?.toUpperCase() || '?'}
                                </div>
                            </button>
                            {userDropdown && (
                                <div className="dash-user-dropdown animate-fade-up">
                                    <div className="dash-dropdown-header">
                                        <strong>{user?.name}</strong>
                                        <span>{user?.email}</span>
                                    </div>
                                    <div className="divider" />
                                    <NavLink to="/dashboard/profile" className="dash-dropdown-item">👤 Profile</NavLink>
                                    <NavLink to="/dashboard/settings" className="dash-dropdown-item">⚙️ Settings</NavLink>
                                    <div className="divider" />
                                    <button className="dash-dropdown-item danger" onClick={handleLogout}>🚪 Logout</button>
                                </div>
                            )}
                        </div>
                    </div>
                </header>

                {/* Page Content */}
                <main className="dash-content">
                    <Routes>
                        <Route index element={<HomeDashboard projects={projects} analytics={analytics} onNewProject={() => setShowCreate(true)} />} />
                        <Route path="works" element={<Works projects={projects} onNewProject={() => { setCreatePrompt(''); setShowCreate(true); }} onRefresh={fetchProjects} />} />
                        <Route path="templates" element={<Templates onNewProject={(p) => { setCreatePrompt(p || ''); setShowCreate(true); }} />} />
                        <Route path="profile" element={<Profile />} />
                        <Route path="settings" element={<Settings />} />
                        <Route path="preview/:id" element={<Preview />} />
                    </Routes>
                </main>
            </div>

            {/* Create Project Modal */}
            {showCreate && (
                <CreateProjectModal
                    initialPrompt={createPrompt}
                    onClose={() => { setShowCreate(false); setCreatePrompt(''); }}
                    onCreated={handleProjectCreated}
                />
            )}
        </div>
    );
}
