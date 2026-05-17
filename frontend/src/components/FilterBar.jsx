import './FilterBar.css';

const CATEGORIES = ['cs.AI', 'cs.LG', 'cs.CL', 'cs.NE', 'cs.CV', 'stat.ML'];
const YEARS = Array.from({ length: 3 }, (_, i) => 2024 + i);
const PER_PAGE = [10, 20, 30];
const SORT_OPTIONS = [
  { value: 'relevance', label: '⚡ Relevance' },
  { value: 'date', label: '📅 Newest First' },
];

export default function FilterBar({ filters, onChange, onSearch }) {
  return (
    <div className="filterbar">
      <div className="filter-group">
        <span className="filter-label">Category</span>
        <div className="chips">
          <span
            className={`chip ${!filters.category ? 'active' : ''}`}
            onClick={() => { onChange('category', null); onSearch(); }}
          >All</span>
          {CATEGORIES.map(cat => (
            <span
              key={cat}
              className={`chip ${filters.category === cat ? 'active' : ''}`}
              onClick={() => { onChange('category', cat); onSearch(); }}
            >{cat}</span>
          ))}
        </div>
      </div>

      <div className="filter-group">
        <span className="filter-label">Year From</span>
        <select
          className="filter-select"
          value={filters.yearFrom || ''}
          onChange={e => { onChange('yearFrom', e.target.value || null); onSearch(); }}
        >
          <option value="">Any</option>
          {YEARS.map(y => <option key={y} value={y}>{y}</option>)}
        </select>
      </div>

      <div className="filter-group">
        <span className="filter-label">Year To</span>
        <select
          className="filter-select"
          value={filters.yearTo || ''}
          onChange={e => { onChange('yearTo', e.target.value || null); onSearch(); }}
        >
          <option value="">Any</option>
          {YEARS.map(y => <option key={y} value={y}>{y}</option>)}
        </select>
      </div>

      <div className="filter-group">
        <span className="filter-label">Sort By</span>
        <select
          className="filter-select"
          value={filters.sortBy}
          onChange={e => { onChange('sortBy', e.target.value); onSearch(); }}
        >
          {SORT_OPTIONS.map(o => <option key={o.value} value={o.value}>{o.label}</option>)}
        </select>
      </div>

      <div className="filter-group">
        <span className="filter-label">Per Page</span>
        <div className="chips">
          {PER_PAGE.map(n => (
            <span
              key={n}
              className={`chip ${filters.perPage === n ? 'active' : ''}`}
              onClick={() => { onChange('perPage', n); onSearch(); }}
            >{n}</span>
          ))}
        </div>
      </div>
    </div>
  );
}
