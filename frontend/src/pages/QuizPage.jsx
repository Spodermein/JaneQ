import { useEffect, useState } from "react";
import { useNavigate, useParams } from "react-router-dom";
import client from "../api/client";
import QuestionCard from "../components/QuestionCard";

function QuizPage() {
  const { id } = useParams();
  const navigate = useNavigate();

  const [questions, setQuestions] = useState([]);
  const [answers, setAnswers] = useState({});
  const [currentIndex, setCurrentIndex] = useState(0);
  const [timeLeft, setTimeLeft] = useState(60);

  useEffect(() => {
    const fetchQuestions = async () => {
      const res = await client.get(`/questions/${id}`);
      setQuestions(res.data);
    };
    fetchQuestions();
  }, [id]);

  useEffect(() => {
    if (timeLeft <= 0) {
      handleSubmit();
      return;
    }

    const timer = setInterval(() => {
      setTimeLeft((prev) => prev - 1);
    }, 1000);

    return () => clearInterval(timer);
  }, [timeLeft]);

  const handleSelect = (questionId, option) => {
    setAnswers((prev) => ({
      ...prev,
      [questionId]: option,
    }));
  };

  const handleSubmit = async () => {
    const user = JSON.parse(localStorage.getItem("user"));

    const payload = {
      quiz_type_id: Number(id),
      username: user.username,
      answers: Object.entries(answers).map(([qid, ans]) => ({
        question_id: Number(qid),
        selected_answer: ans,
      })),
    };

    const res = await client.post("/submit", payload);
    navigate("/result", { state: res.data });
  };

  return (
    <div className="container">
      <h1>Quiz</h1>
      <h2>Time left: {timeLeft}s</h2>
      <h3>
        Question {currentIndex + 1} / {questions.length}
      </h3>

      {questions.length > 0 && (
        <QuestionCard
          question={questions[currentIndex]}
          selectedAnswer={answers[questions[currentIndex].id]}
          onSelect={handleSelect}
        />
      )}

      <div style={{ display: "flex", gap: "10px" }}>
        <button
          onClick={() => setCurrentIndex((prev) => prev - 1)}
          disabled={currentIndex === 0}
        >
          Previous
        </button>

        {currentIndex < questions.length - 1 ? (
          <button
            onClick={() => {
              const currentQ = questions[currentIndex];
              if (!answers[currentQ.id]) {
                alert("Answer first!");
                return;
              }
              setCurrentIndex((prev) => prev + 1);
            }}
          >
            Next
          </button>
        ) : (
          <button onClick={handleSubmit}>Submit</button>
        )}
      </div>
    </div>
  );
}

export default QuizPage;