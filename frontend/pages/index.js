
import { useState } from "react";

export default function Home() {
  const [name, setName] = useState("");
  const [questions, setQuestions] = useState([]);

  const login = async () => {
    const res = await fetch("http://localhost:8000/login", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ name, grade: 3 })
    });
    const data = await res.json();
    loadQuestions(data.user_id);
  };

  const loadQuestions = async (user_id) => {
    const res = await fetch(`http://localhost:8000/questions/${user_id}`);
    const data = await res.json();
    setQuestions(data);
  };

  return (
    <div style={{ padding: 20 }}>
      <h1>Singapore Math MVP</h1>
      <input
        placeholder="Nhập tên học sinh"
        value={name}
        onChange={(e) => setName(e.target.value)}
      />
      <button onClick={login}>Bắt đầu học</button>

      <ul>
        {questions.map((q, i) => (
          <li key={i}>{q.question_text}</li>
        ))}
      </ul>
    </div>
  );
}
