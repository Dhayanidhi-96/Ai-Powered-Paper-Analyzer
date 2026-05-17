const BASE_URL = 'http://localhost:8000';

export const searchPapers = async ({ query, topK = 10, category = null, yearFrom = null, yearTo = null, sortBy = 'relevance' }) => {
  const params = new URLSearchParams({ query, top_k: topK, sort_by: sortBy });
  if (category) params.append('category', category);
  if (yearFrom) params.append('year_from', yearFrom);
  if (yearTo) params.append('year_to', yearTo);
  const res = await fetch(`${BASE_URL}/search?${params}`);
  return res.json();
};

export const getCategories = async () => {
  const res = await fetch(`${BASE_URL}/categories`);
  return res.json();
};

export const getStats = async () => {
  const res = await fetch(`${BASE_URL}/stats`);
  return res.json();
};

export const getPaperSummary = async (paperId) => {
  const res = await fetch(`${BASE_URL}/papers/${paperId}/summary`);
  if (!res.ok) return null;
  return res.json();
};

export const getAutocomplete = async (query) => {
  const res = await fetch(`${BASE_URL}/autocomplete?query=${encodeURIComponent(query)}&limit=6`);
  return res.json();
};

export const chatWithPaper = async (paperId, message, history = []) => {
  const res = await fetch(`${BASE_URL}/papers/${paperId}/chat`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ message, history }),
  });
  if (!res.ok) {
    const err = await res.json().catch(() => ({}));
    throw new Error(err.detail || `Chat API error: ${res.status}`);
  }
  return res.json();
};
