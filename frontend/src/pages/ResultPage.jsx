import { useLocation, useNavigate } from "react-router-dom";

function ResultPage() {
  const { state } = useLocation();
  const navigate = useNavigate();

  if (!state) return <p>No result</p>;

  return (
    <div className="container">
      <h1>Result</h1>
      <h2>
        Score: {state.score} / {state.total}
      </h2>

      {state.results.map((item) => (
        <div key={item.question_id} className="card">
          <p><strong>{item.question}</strong></p>
          <p>Your answer: {item.selected_answer}</p>
          <p>Correct answer: {item.correct_answer}</p>
          <p style={{ color: item.is_correct ? "green" : "red" }}>
            {item.is_correct ? "Correct" : "Incorrect"}
          </p>
        </div>
      ))}

      <button onClick={() => navigate("/home")}>Back</button>
    </div>
  );
}

export default ResultPage;