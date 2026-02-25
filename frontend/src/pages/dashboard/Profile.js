import React, { useState } from 'react';
import { useAuth } from '../../context/AuthContext';
import api from '../../services/api';

export default function Profile() {
    const { user } = useAuth();
    const [form, setForm] = useState({ name: user?.name || '', email: user?.email || '' });
    const [saving, setSaving] = useState(false);
    const [msg, setMsg] = useState('');

    const handleSave = async (e) => {
        e.preventDefault();
        setSaving(true);
        try {
            await api.patch('/auth/profile/', form);
            setMsg('Profile updated successfully!');
            setTimeout(() => setMsg(''), 3000);
        } catch {
            setMsg('Failed to update. Please try again.');
        } finally {
            setSaving(false);
        }
    };

    return (
        <div style={{ maxWidth: 520 }}>
            <div className="dash-page-header">
                <div>
                    <h1 className="dash-page-title">Profile</h1>
                    <p className="dash-page-subtitle">Manage your account information.</p>
                </div>
            </div>

            <div className="card" style={{ padding: '2rem' }}>
                {/* Avatar */}
                <div style={{ display: 'flex', alignItems: 'center', gap: '1.25rem', marginBottom: '2rem' }}>
                    <div style={{
                        width: 72, height: 72, borderRadius: '50%',
                        background: 'var(--gradient-brand)', color: '#fff',
                        display: 'flex', alignItems: 'center', justifyContent: 'center',
                        fontSize: '2rem', fontWeight: 800,
                    }}>
                        {user?.name?.[0]?.toUpperCase()}
                    </div>
                    <div>
                        <div style={{ fontWeight: 700, fontSize: '1.15rem' }}>{user?.name}</div>
                        <div style={{ color: 'var(--text-muted)', fontSize: '0.875rem' }}>{user?.email}</div>
                    </div>
                </div>

                <form onSubmit={handleSave} style={{ display: 'flex', flexDirection: 'column', gap: '1.25rem' }}>
                    <div className="form-group">
                        <label className="form-label">Full Name</label>
                        <input id="profile-name" className="form-input" type="text" value={form.name}
                            onChange={e => setForm(p => ({ ...p, name: e.target.value }))} required />
                    </div>
                    <div className="form-group">
                        <label className="form-label">Email Address</label>
                        <input id="profile-email" className="form-input" type="email" value={form.email}
                            onChange={e => setForm(p => ({ ...p, email: e.target.value }))} required />
                    </div>
                    {msg && <div className={`alert ${msg.includes('success') ? 'alert-success' : 'alert-error'}`}>{msg}</div>}
                    <button id="profile-save" className="btn btn-primary" type="submit" disabled={saving}>
                        {saving ? <span className="spinner" /> : '💾 Save Changes'}
                    </button>
                </form>
            </div>
        </div>
    );
}
