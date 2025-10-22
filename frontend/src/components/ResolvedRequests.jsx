import { useEffect, useState } from "react";

export default function ResolvedRequests() {
  const [resolved, setResolved] = useState([]);

  useEffect(() => {
    fetch("http://127.0.0.1:8000/help-requests")
      .then((res) => res.json())
      .then((data) => {
        const filtered = data.filter((r) => r.status === "resolved");
        setResolved(filtered);
      })
      .catch(console.error);
  }, []);

  return (
    <div className="p-6">
      <h2>Resolved Requests</h2>
      {resolved.length === 0 ? (
        <p>No resolved requests</p>
      ) : (
        <ul>
          {resolved.map((r) => (
            <li key={r.id}>
              <b>{r.customer_name}</b>: {r.answer}
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}
