"""CSS Styles for AI Case Analyzer"""

STYLES = """
<style>
    * { margin: 0; padding: 0; }

    body {
        background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
        color: #e2e8f0;
        font-family: 'Segoe UI', Trebuchet MS, sans-serif;
    }

    .main { padding: 2rem; }

    .header-title {
        font-size: 2.2rem;
        font-weight: 700;
        letter-spacing: -0.5px;
        margin-bottom: 0.5rem;
        background: linear-gradient(120deg, #60a5fa 0%, #a78bfa 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }

    .subtitle {
        font-size: 0.95rem;
        color: #94a3b8;
        margin-bottom: 2rem;
    }

    .divider {
        height: 1px;
        background: linear-gradient(90deg, transparent, #475569, transparent);
        margin: 2rem 0;
    }

    .section-label {
        font-size: 0.9rem;
        text-transform: uppercase;
        color: #64748b;
        letter-spacing: 0.5px;
        margin-bottom: 1.5rem;
        font-weight: 700;
    }

    .commentary-item {
        margin-bottom: 1.2rem;
        padding-left: 1rem;
        border-left: 3px solid #60a5fa;
    }

    .commentary-title {
        font-weight: 700;
        color: #60a5fa;
        margin-bottom: 0.5rem;
        font-size: 0.95rem;
    }

    .commentary-text {
        color: #cbd5e1;
        font-size: 0.9rem;
        line-height: 1.5;
    }

    .dropdown-label {
        font-weight: 600;
        color: #cbd5e1;
        margin-bottom: 0.5rem;
        display: block;
        font-size: 0.9rem;
    }

    .nav-info {
        font-size: 0.95rem;
        color: #94a3b8;
        font-weight: 500;
        text-align: center;
    }

    .case-header {
        margin-bottom: 1.5rem;
        padding-bottom: 1rem;
        border-bottom: 1px solid rgba(148, 163, 184, 0.1);
    }

    .case-id {
        font-size: 1.4rem;
        font-weight: 700;
        letter-spacing: 0.5px;
    }

    .case-id-pass { color: #10b981; }
    .case-id-fail { color: #ef4444; }

    .case-meta {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
        gap: 1.5rem;
        margin-bottom: 2rem;
        padding: 1.5rem 0;
    }

    .meta-item {
        display: flex;
        flex-direction: column;
    }

    .meta-label {
        font-size: 0.8rem;
        color: #64748b;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        margin-bottom: 0.6rem;
        font-weight: 600;
    }

    .meta-value {
        font-size: 1.25rem;
        font-weight: 700;
        color: #e2e8f0;
    }

    .meta-value-score {
        font-size: 1.5rem;
        background: linear-gradient(120deg, #60a5fa, #a78bfa);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }

    .section-title {
        font-size: 0.95rem;
        font-weight: 700;
        color: #cbd5e1;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        margin-bottom: 0.75rem;
        padding-bottom: 0.75rem;
        border-bottom: 2px solid #3b82f6;
        display: inline-block;
    }

    .content-box {
        background: rgba(15, 23, 42, 0.6);
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 3px solid #3b82f6;
        margin-bottom: 1.5rem;
        line-height: 1.6;
        color: #cbd5e1;
        font-size: 0.95rem;
    }
</style>
"""