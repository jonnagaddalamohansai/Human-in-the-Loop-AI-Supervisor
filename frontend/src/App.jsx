import { useEffect, useState } from "react";

function App() {
  const [pendingRequests, setPendingRequests] = useState([]);

  // Fetch pending requests from FastAPI
  const fetchPendingRequests = async () => {
    try {
      const res = await fetch("http://127.0.0.1:8000/help/pending");
      const data = await res.json();
      setPendingRequests(data);
    } catch (err) {
      console.error("Error fetching pending requests:", err);
    }
  };

  useEffect(() => {
    fetchPendingRequests();

    // Optional: auto-refresh every 10 seconds
    const interval = setInterval(fetchPendingRequests, 10000);
    return () => clearInterval(interval);
  }, []);

  return (
    <div style={{ padding: "2rem", fontFamily: "sans-serif" }}>
      <h1>Supervisor Dashboard</h1>
      <h2>Pending Requests</h2>
      {pendingRequests.length === 0 ? (
        <p>No pending requests.</p>
      ) : (
        <table border="1" cellPadding="8" cellSpacing="0">
          <thead>
            <tr>
              <th>ID</th>
              <th>Customer Name</th>
              <th>Question</th>
              <th>Status</th>
            </tr>
          </thead>
          <tbody>
            {pendingRequests.map((req) => (
              <tr key={req.id}>
                <td>{req.id}</td>
                <td>{req.customer_name}</td>
                <td>{req.question}</td>
                <td>{req.status}</td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </div>
  );
}

export default App;
