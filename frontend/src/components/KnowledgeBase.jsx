import { useEffect, useState } from "react";

export default function KnowledgeBase() {
  const [answers, setAnswers] = useState([]);

  useEffect(() => {
    fetch("http://127.0.0.1:8000/kb/")
      .then((res) => res.json())
      .then(setAnswers)
      .catch(console.error);
  }, []);

  return (
    <div className="p-6">
      <h2>Learned Answers</h2>
      {answers.length === 0 ? (
        <p>No learned answers yet.</p>
      ) : (
        <ul>
          {answers.map((a) => (
            <li key={a.id}>
              <b>{a.question}</b>: {a.answer}
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}
