import React, { useEffect, useState } from "react";
import axios from "axios";

function KnowledgeBase() {
  const [entries, setEntries] = useState([]);

  useEffect(() => {
    axios.get("http://127.0.0.1:8000/knowledge_base")
      .then(res => setEntries(res.data))
      .catch(err => console.error(err));
  }, []);

  return (
    <ul>
      {entries.map(entry => (
        <li key={entry.id}>
          <strong>{entry.question}</strong>: {entry.answer}
        </li>
      ))}
    </ul>
  );
}

export default KnowledgeBase;
