import { useState, useEffect } from 'react';
import Navbar from './components/Navbar';
import SearchBar from './components/SearchBar';
import FilterBar from './components/FilterBar';
import PapersTable from './components/PapersTable';
import ReadingList from './components/ReadingList';
import StatsBar from './components/StatsBar';
import PaperChatModal from './components/PaperChatModal';
import { searchPapers, getStats } from './api';
import './App.css';

export default function App() {
  const [theme, setTheme] = useState('dark');
  const [query, setQuery] = useState('');
  const [papers, setPapers] = useState([]);
  const [loading, setLoading] = useState(false);
  const [stats, setStats] = useState(null);
  const [filters, setFilters] = useState({
    category: null,
    yearFrom: null,
    yearTo: null,
    sortBy: 'relevance',
    perPage: 10,
  });
  const [readingList, setReadingList] = useState(() => {
    const saved = localStorage.getItem('readingList');
    return saved ? JSON.parse(saved) : [];
  });
  const [showReadingList, setShowReadingList] = useState(false);
  const [searched, setSearched] = useState(false);
  const [chatPaper, setChatPaper] = useState(null);

  // Sync theme to DOM
  useEffect(() => {
    document.documentElement.setAttribute('data-theme', theme);
  }, [theme]);

  // Persist reading list
  useEffect(() => {
    localStorage.setItem('readingList', JSON.stringify(readingList));
  }, [readingList]);

  // Load stats on mount
  useEffect(() => {
    getStats().then(setStats).catch(() => {});
  }, []);

  const handleSearch = async (q = query) => {
    if (!q.trim()) return;
    setLoading(true);
    setSearched(true);
    try {
      const data = await searchPapers({
        query: q,
        topK: filters.perPage,
        category: filters.category,
        yearFrom: filters.yearFrom,
        yearTo: filters.yearTo,
        sortBy: filters.sortBy,
      });
      setPapers(data.papers || []);
    } catch (e) {
      console.error(e);
    } finally {
      setLoading(false);
    }
  };

  const addToReadingList = (paper) => {
    if (!readingList.find(p => p.id === paper.id)) {
      setReadingList(prev => [...prev, paper]);
    }
  };

  const removeFromReadingList = (paperId) => {
    setReadingList(prev => prev.filter(p => p.id !== paperId));
  };

  return (
    <div className="app">
      <Navbar
        theme={theme}
        onToggleTheme={() => setTheme(t => t === 'dark' ? 'light' : 'dark')}
        readingCount={readingList.length}
        onToggleReadingList={() => setShowReadingList(v => !v)}
        stats={stats}
      />

      <main className="main">
        <div className="search-section">
          <h1 className="hero-title">
            <span className="gradient-text">AI-Powered</span> Research Discovery
          </h1>
          <p className="hero-sub">Search {stats?.total_papers?.toLocaleString() || '13,192'} papers semantically using natural language</p>
          <SearchBar
            value={query}
            onChange={setQuery}
            onSearch={handleSearch}
            loading={loading}
          />
        </div>

        {stats && <StatsBar stats={stats} />}

        <FilterBar
          filters={filters}
          onChange={(key, val) => setFilters(f => ({ ...f, [key]: val }))}
          onSearch={() => handleSearch()}
        />

        <PapersTable
          papers={papers}
          loading={loading}
          searched={searched}
          onDragToBag={addToReadingList}
          readingList={readingList}
          onOpenChat={setChatPaper}
        />
      </main>

      {showReadingList && (
        <ReadingList
          items={readingList}
          onRemove={removeFromReadingList}
          onClose={() => setShowReadingList(false)}
        />
      )}

      {chatPaper && (
        <PaperChatModal
          paper={chatPaper}
          onClose={() => setChatPaper(null)}
        />
      )}
    </div>
  );
}
