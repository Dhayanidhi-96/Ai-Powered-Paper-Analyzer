import './Navbar.css';

export default function Navbar({ theme, onToggleTheme, readingCount, onToggleReadingList, stats }) {
  return (
    <nav className="navbar">
      <div className="navbar-left">
        <div className="logo">
          <span className="logo-icon">🔬</span>
          <div>
            <span className="logo-text">PaperAnalyzer</span>
            <span className="logo-sub">AI Research Discovery</span>
          </div>
        </div>
        {stats && (
          <div className="nav-stats">
            <span className="nav-stat"><strong>{stats.total_papers?.toLocaleString()}</strong> papers</span>
            <span className="nav-dot" />
            <span className="nav-stat"><strong>{stats.total_summaries}</strong> AI insights</span>
            <span className="nav-dot" />
            <span className="nav-stat"><strong>{stats.faiss_vectors?.toLocaleString()}</strong> vectors</span>
          </div>
        )}
      </div>

      <div className="navbar-right">
        <button className="btn btn-ghost" onClick={onToggleReadingList}>
          📚 Reading List
          {readingCount > 0 && <span className="badge-count">{readingCount}</span>}
        </button>
        <button className="btn-icon" onClick={onToggleTheme} title="Toggle theme">
          {theme === 'dark' ? '☀️' : '🌙'}
        </button>
      </div>
    </nav>
  );
}
