import { motion } from "framer-motion";

function QuestionCard({ question, selectedAnswer, onSelect }) {
  return (
    <motion.div
      initial={{ opacity: 0, x: 30, scale: 0.95 }}
      animate={{ opacity: 1, x: 0, scale: 1 }}
      transition={{ duration: 0.3 }}
      className="card"
    >
      <h3>{question.question}</h3>

      {question.options.map((option) => (
        <label
          key={option}
          style={{
            display: "block",
            marginBottom: "10px",
            padding: "12px",
            borderRadius: "10px",
            background: selectedAnswer === option 
              ? "linear-gradient(135deg, #3b82f6, #6366f1)" 
              : "rgba(255,255,255,0.08)",
            color: "white", // 🔥 IMPORTANT FIX
            border: "1px solid rgba(255,255,255,0.1)"
          }}
        >
          <input
            type="radio"
            name={`question-${question.id}`}
            value={option}
            checked={selectedAnswer === option}
            onChange={() => onSelect(question.id, option)}
            style={{
              marginRight: "10px",
              accentColor: "#3b82f6" // 🔥 makes radio visible
            }}
          />
          {option}
        </label>
      ))}
    </motion.div>
  );
}

export default QuestionCard;