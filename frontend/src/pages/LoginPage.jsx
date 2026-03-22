import { useState } from "react";
import { useNavigate } from "react-router-dom";
import client from "../api/client";

function LoginPage() {
  const [form, setForm] = useState({ username: "", password: "" });
  const [error, setError] = useState("");
  const navigate = useNavigate();

  const handleChange = (e) => {
    setForm({
      ...form,
      [e.target.name]: e.target.value,
    });
  };

  const handleLogin = async (e) => {
    e.preventDefault();
    setError("");

    try {
      const res = await client.post("/login", form);
      localStorage.setItem("user", JSON.stringify(res.data.user));
      navigate("/home");
    } catch (err) {
      setError(err.response?.data?.detail || "Login failed.");
    }
  };

  return (
    <div className="container" style={{ display: "flex", justifyContent: "center" }}>
      <div className="card" style={{ width: "100%", maxWidth: "400px" }}>
        <h1>JaneQ Login</h1>

        <form onSubmit={handleLogin}>
          <div style={{ display: "flex", flexDirection: "column", gap: "12px" }}>
            <input
              name="username"
              placeholder="Username"
              value={form.username}
              onChange={handleChange}
            />

            <input
              name="password"
              type="password"
              placeholder="Password"
              value={form.password}
              onChange={handleChange}
            />

            <button type="submit" style={{ marginTop: "10px" }}>
              Login
            </button>
          </div>
        </form>

        {error && <p style={{ color: "red" }}>{error}</p>}

        <p style={{ marginTop: "16px" }}>
          admin / admin123
        </p>
      </div>
    </div>
  );
}

export default LoginPage;