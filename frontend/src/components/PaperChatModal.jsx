import { useState, useEffect, useRef } from 'react';
import { getPaperSummary, chatWithPaper } from '../api';
import './PaperChatModal.css';

// ── Insight card ──────────────────────────────────────────────
function InsightCard({ icon, label, content, accent }) {
  if (!content) return null;
  return (
    <div className="insight-card" style={{ '--card-accent': accent }}>
      <div className="insight-card-header">
        <span className="insight-icon">{icon}</span>
        <span className="insight-label">{label}</span>
      </div>
      <p className="insight-text">{content}</p>
    </div>
  );
}

// ── Typing indicator (three bouncing dots) ────────────────────
function TypingIndicator() {
  return (
    <div className="chat-msg assistant">
      <div className="msg-avatar">🤖</div>
      <div className="msg-bubble typing">
        <span /><span /><span />
      </div>
    </div>
  );
}

// ── Single chat message ───────────────────────────────────────
function ChatMessage({ role, content }) {
  const isUser = role === 'user';
  // Simple markdown-like rendering: preserve newlines, bold **text**
  const renderContent = (text) =>
    text.split('\n').map((line, i) => {
      const parts = line.split(/\*\*(.*?)\*\*/g);
      return (
        <span key={i}>
          {parts.map((part, j) =>
            j % 2 === 1 ? <strong key={j}>{part}</strong> : part
          )}
          {i < text.split('\n').length - 1 && <br />}
        </span>
      );
    });

  return (
    <div className={`chat-msg ${isUser ? 'user' : 'assistant'}`}>
      {!isUser && <div className="msg-avatar">🤖</div>}
      <div className="msg-bubble">{renderContent(content)}</div>
      {isUser && <div className="msg-avatar user-avatar">You</div>}
    </div>
  );
}

// ── Main modal component ──────────────────────────────────────
export default function PaperChatModal({ paper, onClose }) {
  const [summary, setSummary] = useState(null);
  const [summaryLoading, setSummaryLoading] = useState(true);
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState('');
  const [chatLoading, setChatLoading] = useState(false);
  const [error, setError] = useState('');

  const messagesEndRef = useRef(null);
  const inputRef = useRef(null);

  // Lock body scroll while modal is open
  useEffect(() => {
    document.body.style.overflow = 'hidden';
    return () => { document.body.style.overflow = ''; };
  }, []);

  // Close on Escape key
  useEffect(() => {
    const handler = (e) => { if (e.key === 'Escape') onClose(); };
    window.addEventListener('keydown', handler);
    return () => window.removeEventListener('keydown', handler);
  }, [onClose]);

  // Load AI summary + show welcome message
  useEffect(() => {
    setSummaryLoading(true);
    getPaperSummary(paper.id)
      .then((data) => {
        setSummary(data);
        setMessages([{
          role: 'assistant',
          content: `Hi! I've fully analyzed **"${paper.title}"**.\n\nYou can see the complete AI breakdown above — summary, problem, research gaps, and future work.\n\nFeel free to ask me anything about this paper — methodology, results, implications, or how it compares to other work! 🚀`,
        }]);
      })
      .catch(() => {
        setSummary(null);
        setMessages([{
          role: 'assistant',
          content: `Hi! I have context on **"${paper.title}"** from its abstract.\n\nNo AI analysis has been generated for this paper yet, but I can still answer questions based on the abstract. Ask away! 🔬`,
        }]);
      })
      .finally(() => setSummaryLoading(false));
  }, [paper.id, paper.title]);

  // Auto-scroll chat to bottom on new message
  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages, chatLoading]);

  const handleSend = async () => {
    const text = input.trim();
    if (!text || chatLoading) return;

    setInput('');
    setError('');

    const userMsg = { role: 'user', content: text };
    const updatedMessages = [...messages, userMsg];
    setMessages(updatedMessages);
    setChatLoading(true);

    // Build history for API (exclude the initial welcome message for cleanliness)
    const history = updatedMessages.slice(0, -1).map(m => ({
      role: m.role,
      content: m.content,
    }));

    try {
      const data = await chatWithPaper(paper.id, text, history);
      setMessages(prev => [...prev, { role: 'assistant', content: data.reply }]);
    } catch (e) {
      setError(e.message || 'Something went wrong. Please try again.');
      setMessages(prev => [...prev, {
        role: 'assistant',
        content: `⚠️ ${e.message || 'Failed to get a response. Please check your GROQ_API_KEY.'}`,
      }]);
    } finally {
      setChatLoading(false);
      inputRef.current?.focus();
    }
  };

  const handleKeyDown = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSend();
    }
  };

  const authors = Array.isArray(paper.authors)
    ? paper.authors.slice(0, 3).join(', ') + (paper.authors.length > 3 ? ' et al.' : '')
    : paper.authors;

  const suggestedQuestions = [
    'What methodology does this paper use?',
    'What are the key results and contributions?',
    'How does this compare to prior work?',
    'What datasets or benchmarks were used?',
  ];

  return (
    <>
      {/* Backdrop */}
      <div className="chat-modal-backdrop" onClick={onClose} />

      {/* Slide-in panel */}
      <div className="chat-panel" role="dialog" aria-modal="true">

        {/* ── Panel Header ── */}
        <div className="chat-panel-header">
          <div className="chat-panel-meta">
            <div className="chat-panel-title" title={paper.title}>{paper.title}</div>
            <div className="chat-panel-sub">
              <span className="meta-authors">{authors}</span>
              <span className="meta-sep">·</span>
              <span className="meta-date">{paper.published_date?.slice(0, 10)}</span>
              <span className="meta-sep">·</span>
              <span className={`badge ${paper.category?.startsWith('cs') ? 'badge-cs' : 'badge-stat'}`}>
                {paper.category}
              </span>
              <a
                className="meta-arxiv"
                href={paper.url}
                target="_blank"
                rel="noreferrer"
              >
                arXiv ↗
              </a>
            </div>
          </div>
          <button className="chat-close-btn" onClick={onClose} title="Close (Esc)">✕</button>
        </div>

        {/* ── Scrollable body: Insights + Chat ── */}
        <div className="chat-panel-body">

          {/* AI Insights Section */}
          <div className="insights-section">
            <div className="section-heading">
              <span className="section-heading-icon">✨</span>
              <span>AI Analysis</span>
              {summaryLoading && <span className="loading-pill">Loading…</span>}
            </div>

            {summaryLoading ? (
              <div className="insights-skeleton">
                {[1, 2, 3, 4].map(i => <div key={i} className="skeleton-card" />)}
              </div>
            ) : summary ? (
              <div className="insights-grid">
                <InsightCard icon="📝" label="Summary"         content={summary.summary}           accent="#6366f1" />
                <InsightCard icon="🎯" label="Problem"         content={summary.problem_statement} accent="#f59e0b" />
                <InsightCard icon="🔍" label="Research Gaps"   content={summary.research_gaps}     accent="#a78bfa" />
                <InsightCard icon="🚀" label="Future Work"      content={summary.future_work}       accent="#10b981" />
              </div>
            ) : (
              <div className="no-summary">
                <span className="no-summary-icon">⚠️</span>
                <p>No AI analysis yet for this paper.</p>
                <code>python summarizer_cloud.py</code>
              </div>
            )}
          </div>

          {/* Chat Section */}
          <div className="chat-section">
            <div className="section-heading chat-heading">
              <span className="section-heading-icon">💬</span>
              <span>Chat about this paper</span>
            </div>

            {/* Messages */}
            <div className="chat-messages">
              {messages.map((msg, i) => (
                <ChatMessage key={i} role={msg.role} content={msg.content} />
              ))}
              {chatLoading && <TypingIndicator />}
              <div ref={messagesEndRef} />
            </div>

            {/* Suggested questions (only when no user messages yet) */}
            {messages.length <= 1 && !chatLoading && (
              <div className="suggested-questions">
                {suggestedQuestions.map((q) => (
                  <button
                    key={q}
                    className="suggestion-chip"
                    onClick={() => { setInput(q); inputRef.current?.focus(); }}
                  >
                    {q}
                  </button>
                ))}
              </div>
            )}

            {error && <div className="chat-error">{error}</div>}
          </div>
        </div>

        {/* ── Fixed Input Bar ── */}
        <div className="chat-input-bar">
          <textarea
            ref={inputRef}
            className="chat-input"
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyDown={handleKeyDown}
            placeholder="Ask anything about this paper… (Enter to send, Shift+Enter for new line)"
            rows={1}
            disabled={chatLoading}
          />
          <button
            className={`chat-send-btn ${chatLoading ? 'loading' : ''}`}
            onClick={handleSend}
            disabled={!input.trim() || chatLoading}
            title="Send message"
          >
            {chatLoading ? '⏳' : '➤'}
          </button>
        </div>

      </div>
    </>
  );
}
