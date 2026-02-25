import React, { useState } from 'react';

export default function Settings() {
    const [settings, setSettings] = useState({
        emailNotifications: true,
        darkMode: true,
        defaultFrontend: 'react',
        defaultBackend: 'django',
        defaultDatabase: 'postgresql',
    });
    const [saved, setSaved] = useState(false);

    const handleSave = () => {
        setSaved(true);
        setTimeout(() => setSaved(false), 2500);
    };

    const toggle = (key) => setSettings(p => ({ ...p, [key]: !p[key] }));

    return (
        <div style={{ maxWidth: 560 }}>
            <div className="dash-page-header">
                <div>
                    <h1 className="dash-page-title">Settings</h1>
                    <p className="dash-page-subtitle">Configure your WebXpert preferences.</p>
                </div>
            </div>

            <div style={{ display: 'flex', flexDirection: 'column', gap: '1.25rem' }}>
                {/* Notifications */}
                <div className="card" style={{ padding: '1.5rem' }}>
                    <h3 style={{ marginBottom: '1.25rem', fontWeight: 700 }}>Notifications</h3>
                    <ToggleRow label="Email Notifications" desc="Receive emails when projects are generated."
                        value={settings.emailNotifications} onToggle={() => toggle('emailNotifications')} />
                </div>

                {/* Default Tech Stack */}
                <div className="card" style={{ padding: '1.5rem' }}>
                    <h3 style={{ marginBottom: '1.25rem', fontWeight: 700 }}>Default Tech Stack</h3>
                    <div style={{ display: 'flex', flexDirection: 'column', gap: '1rem' }}>
                        <SelectRow label="Frontend" value={settings.defaultFrontend}
                            options={['react', 'html', 'nextjs']}
                            onChange={v => setSettings(p => ({ ...p, defaultFrontend: v }))} />
                        <SelectRow label="Backend" value={settings.defaultBackend}
                            options={['django', 'nodejs']}
                            onChange={v => setSettings(p => ({ ...p, defaultBackend: v }))} />
                        <SelectRow label="Database" value={settings.defaultDatabase}
                            options={['postgresql', 'mysql']}
                            onChange={v => setSettings(p => ({ ...p, defaultDatabase: v }))} />
                    </div>
                </div>

                {saved && <div className="alert alert-success">✅ Settings saved!</div>}
                <button id="settings-save" className="btn btn-primary btn-lg" onClick={handleSave}>
                    💾 Save Settings
                </button>
            </div>
        </div>
    );
}

const ToggleRow = ({ label, desc, value, onToggle }) => (
    <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', gap: '1rem' }}>
        <div>
            <div style={{ fontWeight: 500, fontSize: '0.9rem' }}>{label}</div>
            {desc && <div style={{ color: 'var(--text-muted)', fontSize: '0.8rem', marginTop: '0.2rem' }}>{desc}</div>}
        </div>
        <button
            onClick={onToggle}
            style={{
                width: 44, height: 24, borderRadius: 12,
                background: value ? 'var(--primary)' : 'var(--bg-elevated)',
                border: '1px solid var(--border)',
                position: 'relative', cursor: 'pointer', flexShrink: 0,
                transition: 'background 0.2s',
            }}
        >
            <span style={{
                position: 'absolute', top: 2, left: value ? 22 : 2,
                width: 18, height: 18, borderRadius: '50%', background: '#fff',
                transition: 'left 0.2s',
            }} />
        </button>
    </div>
);

const SelectRow = ({ label, value, options, onChange }) => (
    <div className="form-group">
        <label className="form-label">{label}</label>
        <select className="form-input" value={value} onChange={e => onChange(e.target.value)}>
            {options.map(o => <option key={o} value={o}>{o.charAt(0).toUpperCase() + o.slice(1)}</option>)}
        </select>
    </div>
);
