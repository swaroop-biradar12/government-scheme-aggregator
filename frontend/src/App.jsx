import { useState, useEffect } from 'react';
import './App.css';

const API = 'http://127.0.0.1:8000';

function App() {
  const [schemes, setSchemes] = useState([]);
  const [query, setQuery] = useState('');
  const [state, setState] = useState('');
  const [category, setCategory] = useState('');
  const [age, setAge] = useState('');
  const [income, setIncome] = useState('');
  const [land, setLand] = useState('');
  const [selected, setSelected] = useState(null);

  const loadAll = () => {
    fetch(`${API}/schemes`)
      .then(res => res.json())
      .then(data => setSchemes(data));
  };

  useEffect(() => {
    loadAll();
  }, []);

  const handleSearch = () => {
    if (!query.trim()) return loadAll();
    fetch(`${API}/search?q=${encodeURIComponent(query)}`)
      .then(res => res.json())
      .then(data => setSchemes(data));
  };

  const handleRecommend = () => {
    fetch(`${API}/recommend`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        state: state || null,
        category: category || null,
        age: age ? Number(age) : null,
        income: income ? Number(income) : null,
        land_holding: land ? Number(land) : null,
      }),
    })
      .then(res => res.json())
      .then(data => setSchemes(data));
  };

  return (
    <div className="container">
      <h1>Government Scheme Aggregator</h1>

      <div className="controls">
        <input
          placeholder="Search schemes..."
          value={query}
          onChange={e => setQuery(e.target.value)}
        />
        <button onClick={handleSearch}>Search</button>
        <button onClick={loadAll}>Show All</button>
      </div>

      <div className="controls">
        <input
          placeholder="State (e.g. Maharashtra)"
          value={state}
          onChange={e => setState(e.target.value)}
        />
        <input
          placeholder="Category (e.g. Insurance)"
          value={category}
          onChange={e => setCategory(e.target.value)}
        />
      </div>

      <div className="controls">
        <input
          placeholder="Age"
          value={age}
          onChange={e => setAge(e.target.value)}
        />
        <input
          placeholder="Annual Income (₹)"
          value={income}
          onChange={e => setIncome(e.target.value)}
        />
        <input
          placeholder="Land Holding (acres)"
          value={land}
          onChange={e => setLand(e.target.value)}
        />
        <button onClick={handleRecommend}>Recommend</button>
      </div>

      <div className="grid">
        {schemes.map(scheme => (
          <div key={scheme.id} className="card" onClick={() => setSelected(scheme)}>
            <h3>{scheme.name}</h3>
            <p className="category">{scheme.category} · {scheme.state}</p>
            <p>{scheme.description}</p>
          </div>
        ))}
      </div>

      {selected && (
        <div className="modal-backdrop" onClick={() => setSelected(null)}>
          <div className="modal" onClick={e => e.stopPropagation()}>
            <h2>{selected.name}</h2>
            <p><strong>Ministry:</strong> {selected.ministry}</p>
            <p><strong>Description:</strong> {selected.description}</p>
            <p><strong>Benefits:</strong></p>
            <ul>{selected.benefits?.map((b, i) => <li key={i}>{b}</li>)}</ul>
            <p><strong>Documents Required:</strong></p>
            <ul>{selected.documents_required?.map((d, i) => <li key={i}>{d}</li>)}</ul>
            {selected.eligibility && (
              <>
                <p><strong>Eligibility:</strong></p>
                <ul>
                  {selected.eligibility.min_age && <li>Minimum age: {selected.eligibility.min_age}</li>}
                  {selected.eligibility.max_age && <li>Maximum age: {selected.eligibility.max_age}</li>}
                  {selected.eligibility.max_income && <li>Income limit: ₹{selected.eligibility.max_income}</li>}
                  {selected.eligibility.max_land_holding && <li>Max land holding: {selected.eligibility.max_land_holding} acres</li>}
                  {selected.eligibility.farmer_type && <li>{selected.eligibility.farmer_type}</li>}
                </ul>
              </>
            )}
            <p><a href={selected.official_link} target="_blank" rel="noreferrer">Official Link</a></p>
            <button onClick={() => setSelected(null)}>Close</button>
          </div>
        </div>
      )}
    </div>
  );
}

export default App;