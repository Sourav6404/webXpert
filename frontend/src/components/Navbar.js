import React, { useState } from 'react';
import { useAuth } from '../context/AuthContext';
import './Navbar.css';

const Navbar = ({ onAuthOpen }) => {
    const { isAuthenticated, user, logout } = useAuth();
    const [menuOpen, setMenuOpen] = useState(false);

    const scrollTo = (id) => {
        const el = document.getElementById(id);
        if (el) el.scrollIntoView({ behavior: 'smooth' });
        setMenuOpen(false);
    };

    return (
        <nav className="landing-nav">
            <div className="nav-container">
                {/* Logo */}
                <a href="/" className="nav-logo">
                    <span className="nav-logo-icon">⚡</span>
                    <span className="gradient-text">WebXpert</span>
                </a>

                {/* Desktop Links */}
                <div className="nav-links">
                    <button className="nav-link" onClick={() => scrollTo('home')}>Home</button>
                    <button className="nav-link" onClick={() => scrollTo('services')}>Services</button>
                    <button className="nav-link" onClick={() => scrollTo('about')}>About</button>
                    <button className="nav-link" onClick={() => scrollTo('contact')}>Contact</button>
                </div>

                {/* Auth Buttons */}
                <div className="nav-auth">
                    {isAuthenticated ? (
                        <div className="nav-user">
                            <span className="nav-user-name">👋 {user?.name?.split(' ')[0]}</span>
                            <a href="/dashboard" className="btn btn-primary btn-sm">Dashboard</a>
                            <button className="btn btn-ghost btn-sm" onClick={logout}>Logout</button>
                        </div>
                    ) : (
                        <>
                            <button id="nav-signin" className="btn btn-ghost btn-sm" onClick={() => onAuthOpen('login')}>Sign In</button>
                            <button id="nav-signup" className="btn btn-primary btn-sm" onClick={() => onAuthOpen('signup')}>Sign Up</button>
                        </>
                    )}
                </div>

                {/* Mobile Hamburger */}
                <button className="nav-hamburger" onClick={() => setMenuOpen(!menuOpen)} aria-label="Toggle menu">
                    <span className={`hamburger-line ${menuOpen ? 'open' : ''}`} />
                    <span className={`hamburger-line ${menuOpen ? 'open' : ''}`} />
                    <span className={`hamburger-line ${menuOpen ? 'open' : ''}`} />
                </button>
            </div>

            {/* Mobile Menu */}
            {menuOpen && (
                <div className="nav-mobile-menu animate-fade-up">
                    <button className="mobile-link" onClick={() => scrollTo('home')}>Home</button>
                    <button className="mobile-link" onClick={() => scrollTo('services')}>Services</button>
                    <button className="mobile-link" onClick={() => scrollTo('about')}>About</button>
                    <button className="mobile-link" onClick={() => scrollTo('contact')}>Contact</button>
                    <div className="mobile-auth">
                        <button className="btn btn-outline w-full" onClick={() => { onAuthOpen('login'); setMenuOpen(false); }}>Sign In</button>
                        <button className="btn btn-primary w-full" onClick={() => { onAuthOpen('signup'); setMenuOpen(false); }}>Sign Up</button>
                    </div>
                </div>
            )}
        </nav>
    );
};

export default Navbar;
