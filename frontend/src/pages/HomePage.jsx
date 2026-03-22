import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import client from "../api/client";

function HomePage() {
  const [types, setTypes] = useState([]);
  const navigate = useNavigate();

  useEffect(() => {
    const fetchTypes = async () => {
      const res = await client.get("/quiz-types");
      setTypes(res.data);
    };
    fetchTypes();
  }, []);

  const logout = () => {
    localStorage.removeItem("user");
    navigate("/");
  };

  return (
    <div className="container">
      <h1>Choose Your Quiz</h1>

      <div className="top-bar">
        <button onClick={() => navigate("/history")}>
          History
        </button>
        <button onClick={logout}>
          Logout
        </button>
      </div>

      {types.map((type) => (
        <div
          key={type.id}
          className="card"
          onClick={() => navigate(`/quiz/${type.id}`)}
          style={{ cursor: "pointer" }}
        >
          <h3 style={{ margin: 0 }}>{type.name}</h3>
        </div>
      ))}
    </div>
  );
}

export default HomePage;