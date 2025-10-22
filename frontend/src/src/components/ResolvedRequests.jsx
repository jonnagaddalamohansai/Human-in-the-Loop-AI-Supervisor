import React, { useEffect, useState } from "react";
import axios from "axios";

function ResolvedRequests() {
  const [requests, setRequests] = useState([]);

  useEffect(() => {
    axios.get("http://127.0.0.1:8000/help_requests/resolved")
      .then(res => setRequests(res.data))
      .catch(err => console.error(err));
  }, []);

  return (
    <ul>
      {requests.map(req => (
        <li key={req.id}>
          <strong>{req.customer_name}</strong>: {req.question} → {req.answer}
        </li>
      ))}
    </ul>
  );
}

export default ResolvedRequests;
