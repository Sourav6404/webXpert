import React, { useState } from 'react';
import { useAuth } from '../context/AuthContext';
import { useNavigate } from 'react-router-dom';
import './AuthModal.css';

const AuthModal = ({ onClose, initialMode = 'login' }) => {
    const [mode, setMode] = useState(initialMode); // 'login' | 'signup'
    const [formData, setFormData] = useState({ name: '', email: '', password: '' });
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState('');
    const { login, register } = useAuth();
    const navigate = useNavigate();

    const handleChange = (e) => {
        setFormData(prev => ({ ...prev, [e.target.name]: e.target.value }));
        setError('');
    };

    const handleSubmit = async (e) => {
        e.preventDefault();
        setLoading(true);
        setError('');
        try {
            if (mode === 'login') {
                await login(formData.email, formData.password);
            } else {
                await register(formData.name, formData.email, formData.password);
            }
            onClose();
            navigate('/dashboard');
        } catch (err) {
            const data = err.response?.data;
            if (typeof data === 'object') {
                const msgs = Object.values(data).flat().join(' ');
                setError(msgs || 'Something went wrong. Please try again.');
            } else {
                setError('Something went wrong. Please try again.');
            }
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="modal-overlay" onClick={(e) => e.target === e.currentTarget && onClose()}>
            <div className="modal-box animate-fade-up">
                {/* Close */}
                <button className="modal-close" onClick={onClose} aria-label="Close">✕</button>

                {/* Logo */}
                <div className="modal-logo">
                    <span className="modal-logo-icon">⚡</span>
                    <span className="gradient-text">WebXpert</span>
                </div>

                {/* Tabs */}
                <div className="modal-tabs">
                    <button
                        className={`modal-tab ${mode === 'login' ? 'active' : ''}`}
                        onClick={() => { setMode('login'); setError(''); }}
                    >
                        Sign In
                    </button>
                    <button
                        className={`modal-tab ${mode === 'signup' ? 'active' : ''}`}
                        onClick={() => { setMode('signup'); setError(''); }}
                    >
                        Sign Up
                    </button>
                </div>

                {/* Form */}
                <form className="modal-form" onSubmit={handleSubmit}>
                    {mode === 'signup' && (
                        <div className="form-group">
                            <label className="form-label">Full Name</label>
                            <input
                                id="auth-name"
                                className="form-input"
                                type="text"
                                name="name"
                                placeholder="John Doe"
                                value={formData.name}
                                onChange={handleChange}
                                required
                                autoComplete="name"
                            />
                        </div>
                    )}
                    <div className="form-group">
                        <label className="form-label">Email Address</label>
                        <input
                            id="auth-email"
                            className="form-input"
                            type="email"
                            name="email"
                            placeholder="you@example.com"
                            value={formData.email}
                            onChange={handleChange}
                            required
                            autoComplete="email"
                        />
                    </div>
                    <div className="form-group">
                        <label className="form-label">Password</label>
                        <input
                            id="auth-password"
                            className="form-input"
                            type="password"
                            name="password"
                            placeholder="Min 8 characters"
                            value={formData.password}
                            onChange={handleChange}
                            required
                            minLength={8}
                            autoComplete={mode === 'login' ? 'current-password' : 'new-password'}
                        />
                    </div>

                    {error && <div className="alert alert-error">{error}</div>}

                    <button id="auth-submit" className="btn btn-primary btn-lg w-full" type="submit" disabled={loading}>
                        {loading ? <span className="spinner" /> : null}
                        {loading ? 'Please wait...' : mode === 'login' ? 'Sign In' : 'Create Account'}
                    </button>
                </form>

                {/* Toggle */}
                <p className="modal-toggle">
                    {mode === 'login' ? "Don't have an account?" : "Already have an account?"}
                    &nbsp;
                    <button
                        className="modal-toggle-btn"
                        onClick={() => { setMode(mode === 'login' ? 'signup' : 'login'); setError(''); }}
                    >
                        {mode === 'login' ? 'Create Account' : 'Sign In'}
                    </button>
                </p>
            </div>
        </div>
    );
};

export default AuthModal;
