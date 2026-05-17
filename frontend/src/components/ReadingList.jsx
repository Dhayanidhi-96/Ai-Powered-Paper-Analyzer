import { useState } from 'react';
import './ReadingList.css';

export default function ReadingList({ items, onRemove, onClose }) {
  const [dragOver, setDragOver] = useState(false);

  const handleDragOver = (e) => {
    e.preventDefault();
    e.dataTransfer.dropEffect = 'copy';
    setDragOver(true);
  };

  const handleDrop = (e) => {
    e.preventDefault();
    setDragOver(false);
  };

  const exportList = () => {
    const text = items.map((p, i) =>
      `${i + 1}. ${p.title}\n   Authors: ${Array.isArray(p.authors) ? p.authors.join(', ') : p.authors}\n   URL: ${p.url}\n   Category: ${p.category} | Date: ${p.published_date}\n`
    ).join('\n');
    const blob = new Blob([text], { type: 'text/plain' });
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = 'reading-list.txt';
    a.click();
  };

  return (
    <div className="reading-panel">
      <div className="reading-header">
        <div>
          <h3 className="reading-title">📚 Reading List</h3>
          <span className="reading-count">{items.length} papers saved</span>
        </div>
        <div className="reading-actions">
          {items.length > 0 && (
            <button className="btn btn-ghost" onClick={exportList} title="Export as text">
              💾 Export
            </button>
          )}
          <button className="btn-icon" onClick={onClose}>✕</button>
        </div>
      </div>

      <div
        className={`drop-zone ${dragOver ? 'active' : ''} ${items.length > 0 ? 'has-items' : ''}`}
        onDragOver={handleDragOver}
        onDragLeave={() => setDragOver(false)}
        onDrop={handleDrop}
      >
        {items.length === 0 && (
          <div className="drop-placeholder">
            <span className="drop-icon">📌</span>
            <p>Drag papers here to save</p>
            <p className="drop-hint">Click 📌 on any row or drag the row here</p>
          </div>
        )}

        {items.map(paper => (
          <div key={paper.id} className="reading-item">
            <div className="reading-item-content">
              <a href={paper.url} target="_blank" rel="noreferrer" className="reading-item-title">
                {paper.title}
              </a>
              <span className="reading-item-meta">
                {paper.category} · {paper.published_date?.slice(0, 10)}
              </span>
            </div>
            <button className="btn-icon remove-btn" onClick={() => onRemove(paper.id)} title="Remove">✕</button>
          </div>
        ))}
      </div>
    </div>
  );
}
