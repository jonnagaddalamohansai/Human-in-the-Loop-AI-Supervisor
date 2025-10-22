import { useEffect, useState } from "react";
import axios from "axios";

export default function PendingRequests() {
  const [requests, setRequests] = useState([]);

  useEffect(() => {
    fetchPending();
  }, []);

  const fetchPending = async () => {
    try {
      const res = await axios.get("http://127.0.0.1:8000/help/pending");
      setRequests(res.data);
    } catch (err) {
      console.error("Failed to fetch help requests", err);
    }
  };

  return (
    <div>
      <h2>Pending Requests</h2>
      {requests.length === 0 && <p>No pending requests.</p>}
      <ul>
        {requests.map((r) => (
          <li key={r.id}>
            <b>Q:</b> {r.question} <br />
            <b>Status:</b> {r.status}
          </li>
        ))}
      </ul>
    </div>
  );
}
