import './StatsBar.css';

export default function StatsBar({ stats }) {
  return (
    <div className="statsbar">
      <div className="stat-card">
        <span className="stat-icon">📄</span>
        <div>
          <div className="stat-value">{stats.total_papers?.toLocaleString()}</div>
          <div className="stat-label">Total Papers</div>
        </div>
      </div>
      <div className="stat-card">
        <span className="stat-icon">🤖</span>
        <div>
          <div className="stat-value">{stats.total_summaries}</div>
          <div className="stat-label">AI Summaries</div>
        </div>
      </div>
      <div className="stat-card">
        <span className="stat-icon">🔢</span>
        <div>
          <div className="stat-value">{stats.faiss_vectors?.toLocaleString()}</div>
          <div className="stat-label">Vector Index</div>
        </div>
      </div>
      <div className="stat-card">
        <span className="stat-icon">📅</span>
        <div>
          <div className="stat-value">{stats.date_range?.oldest?.slice(0,4)} – {stats.date_range?.newest?.slice(0,4)}</div>
          <div className="stat-label">Date Range</div>
        </div>
      </div>
    </div>
  );
}
