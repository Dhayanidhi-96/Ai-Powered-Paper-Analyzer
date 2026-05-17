import { useState, useRef, useEffect } from 'react';
import { getAutocomplete } from '../api';
import './SearchBar.css';

export default function SearchBar({ value, onChange, onSearch, loading }) {
  const [suggestions, setSuggestions] = useState([]);
  const [showSuggestions, setShowSuggestions] = useState(false);
  const debounceRef = useRef(null);
  const inputRef = useRef(null);

  const handleInput = (e) => {
    const val = e.target.value;
    onChange(val);
    clearTimeout(debounceRef.current);
    if (val.length > 2) {
      debounceRef.current = setTimeout(async () => {
        try {
          const data = await getAutocomplete(val);
          setSuggestions(data.suggestions || []);
          setShowSuggestions(true);
        } catch {}
      }, 300);
    } else {
      setSuggestions([]);
      setShowSuggestions(false);
    }
  };

  const handleSelect = (title) => {
    onChange(title);
    setSuggestions([]);
    setShowSuggestions(false);
    onSearch(title);
  };

  const handleKey = (e) => {
    if (e.key === 'Enter') {
      setShowSuggestions(false);
      onSearch();
    }
    if (e.key === 'Escape') setShowSuggestions(false);
  };

  useEffect(() => {
    const handler = (e) => {
      if (!inputRef.current?.contains(e.target)) setShowSuggestions(false);
    };
    document.addEventListener('mousedown', handler);
    return () => document.removeEventListener('mousedown', handler);
  }, []);

  return (
    <div className="searchbar-wrap" ref={inputRef}>
      <div className="searchbar">
        <span className="search-icon">🔍</span>
        <input
          className="search-input"
          type="text"
          placeholder="Search papers semantically... e.g. 'transformers for image recognition'"
          value={value}
          onChange={handleInput}
          onKeyDown={handleKey}
          onFocus={() => suggestions.length > 0 && setShowSuggestions(true)}
        />
        {loading && <span className="search-spinner" />}
        <button
          className="btn btn-primary search-btn"
          onClick={() => { setShowSuggestions(false); onSearch(); }}
          disabled={loading || !value.trim()}
        >
          {loading ? 'Searching...' : 'Search'}
        </button>
      </div>

      {showSuggestions && suggestions.length > 0 && (
        <ul className="suggestions">
          {suggestions.map((s, i) => (
            <li key={i} className="suggestion-item" onMouseDown={() => handleSelect(s.title)}>
              <span className="suggestion-icon">📄</span>
              <span className="suggestion-title">{s.title}</span>
              <span className={`badge ${getCategoryBadge(s.category)}`}>{s.category}</span>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}

function getCategoryBadge(cat) {
  if (!cat) return 'badge-other';
  if (cat.includes('AI') || cat.includes('NE')) return 'badge-ai';
  if (cat.includes('cs')) return 'badge-cs';
  if (cat.includes('stat')) return 'badge-stat';
  return 'badge-other';
}
