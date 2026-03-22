import { useEffect, useState } from "react";
import client from "../api/client";

function HistoryPage() {
  const [history, setHistory] = useState([]);

  useEffect(() => {
    const fetchHistory = async () => {
      const user = JSON.parse(localStorage.getItem("user"));
      const res = await client.get(`/history/${user.username}`);
      setHistory(res.data);
    };

    fetchHistory();
  }, []);

  return (
    <div style={{ maxWidth: "700px", margin: "40px auto" }}>
      <h1>Quiz History</h1>

      {history.length === 0 && <p>No history yet.</p>}

      {history.map((item) => (
        <div
          key={item.filename}
          style={{
            border: "1px solid #ccc",
            padding: "12px",
            marginBottom: "10px",
          }}
        >
          <p><strong>{item.filename}</strong></p>
          <p>Score: {item.score} / {item.total}</p>
          <p>Date: {item.submitted_at}</p>
        </div>
      ))}
    </div>
  );
}

export default HistoryPage;