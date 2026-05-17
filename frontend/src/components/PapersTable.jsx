import './PapersTable.css';

function getCategoryBadge(cat) {
  if (!cat) return 'badge-other';
  if (cat === 'cs.AI' || cat === 'cs.NE') return 'badge-ai';
  if (cat.startsWith('cs')) return 'badge-cs';
  if (cat.startsWith('stat')) return 'badge-stat';
  return 'badge-other';
}

function PaperRow({ paper, index, onDragToBag, inReadingList, onOpenChat }) {
  const handleDragStart = (e) => {
    e.dataTransfer.setData('paperId', paper.id);
    e.dataTransfer.effectAllowed = 'copy';
  };

  const authors = Array.isArray(paper.authors)
    ? paper.authors.slice(0, 2).join(', ') + (paper.authors.length > 2 ? ' et al.' : '')
    : paper.authors;

  return (
    <tr className="paper-row" draggable onDragStart={handleDragStart} title="Drag to Reading List">
      <td className="col-num">{index + 1}</td>
      <td className="col-title">
        <div className="title-cell">
          <a href={paper.url} target="_blank" rel="noreferrer" className="paper-link" onClick={e => e.stopPropagation()}>
            {paper.title}
          </a>
        </div>
      </td>
      <td className="col-authors">
        <span className="authors-text" title={Array.isArray(paper.authors) ? paper.authors.join(', ') : paper.authors}>
          {authors}
        </span>
      </td>
      <td className="col-abstract">
        <span className="abstract-text">{paper.abstract}</span>
      </td>
      <td className="col-category">
        <span className={`badge ${getCategoryBadge(paper.category)}`}>{paper.category}</span>
      </td>
      <td className="col-date">{paper.published_date?.slice(0, 10)}</td>
      <td className="col-actions">
        <div className="action-btns">
          <button
            className="action-btn analyze-btn"
            onClick={() => onOpenChat(paper)}
            title="AI analysis & chat for this paper"
          >
            Analyze
          </button>
          <button
            className={`btn-icon action-btn ${inReadingList ? 'bookmarked' : ''}`}
            onClick={() => onDragToBag(paper)}
            title={inReadingList ? 'In reading list' : 'Add to reading list'}
          >
            {inReadingList ? '🔖' : '📌'}
          </button>
        </div>
      </td>
    </tr>
  );
}

export default function PapersTable({ papers, loading, searched, onDragToBag, readingList, onOpenChat }) {
  const readingListIds = new Set(readingList.map(p => p.id));

  if (loading) {
    return (
      <div className="table-state">
        <div className="big-spinner" />
        <p>Searching {papers.length > 0 ? 'more ' : ''}papers semantically...</p>
      </div>
    );
  }

  if (!searched) {
    return (
      <div className="table-state empty">
        <div className="empty-icon">🔬</div>
        <h3>Start your research journey</h3>
        <p>Type a natural language query above to discover relevant papers</p>
        <div className="example-queries">
          {['deep learning for NLP', 'graph neural networks', 'reinforcement learning robotics', 'vision transformers'].map(q => (
            <span key={q} className="example-chip">{q}</span>
          ))}
        </div>
      </div>
    );
  }

  if (papers.length === 0) {
    return (
      <div className="table-state empty">
        <div className="empty-icon">🔎</div>
        <h3>No papers found</h3>
        <p>Try a different query or adjust your filters</p>
      </div>
    );
  }

  return (
    <div className="table-wrap">
      <div className="table-header-row">
        <span className="table-count">{papers.length} papers found</span>
        <span className="drag-hint">💡 Drag rows to Reading List</span>
      </div>
      <div className="table-scroll">
        <table className="papers-table">
          <thead>
            <tr>
              <th className="col-num">#</th>
              <th className="col-title">Title</th>
              <th className="col-authors">Authors</th>
              <th className="col-abstract">Abstract</th>
              <th className="col-category">Category</th>
              <th className="col-date">Published</th>
              <th className="col-actions">Actions</th>
            </tr>
          </thead>
          <tbody>
            {papers.map((paper, i) => (
              <PaperRow
                key={paper.id}
                paper={paper}
                index={i}
                onDragToBag={onDragToBag}
                inReadingList={readingListIds.has(paper.id)}
                onOpenChat={onOpenChat}
              />
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
