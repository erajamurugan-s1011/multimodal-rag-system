import { useState } from "react";
import API from "../services/api";
import "../styles/Home.css";

function Home() {

    const [query, setQuery] = useState("");
    const [results, setResults] = useState([]);
    const [image, setImage] = useState(null);
    const [answer, setAnswer] = useState("");
    const [loading, setLoading] = useState(false);

    // ================= TEXT SEARCH =================
    async function handleSearch() {
        try {
            setLoading(true);

            const res = await API.get(`/search?query=${query}`);

            setResults(res.data.results || []);
            setAnswer(res.data.answer || "");

        } catch (err) {
            console.error("Text Search Error:", err);
        } finally {
            setLoading(false);
        }
    }

    // ================= IMAGE SEARCH =================
    async function handleImageSearch() {
        try {
            setLoading(true);

            const formData = new FormData();
            formData.append("file", image);

            const res = await API.post(
                "/image-search",
                formData,
                {
                    headers: {
                        "Content-Type": "multipart/form-data"
                    }
                }
            );

            setResults(res.data.results || []);
            setAnswer(res.data.answer || "");

        } catch (err) {
            console.error("Image Search Error:", err);
        } finally {
            setLoading(false);
        }
    }

    return (
        <div className="container">

            <h1>Multimodal RAG System</h1>

            {/* ================= INPUT SECTION ================= */}
            <div className="search-box">

                <input
                    value={query}
                    onChange={(e) => setQuery(e.target.value)}
                    placeholder="Search products (e.g., running shoes)"
                />

                <button onClick={handleSearch}>
                    Text Search
                </button>

            </div>

            {/* ================= IMAGE SEARCH ================= */}
            <div className="search-box">

                <input
                    type="file"
                    onChange={(e) => setImage(e.target.files[0])}
                />

                <button onClick={handleImageSearch}>
                    Image Search
                </button>

            </div>

            {/* ================= LOADING ================= */}
            {loading && (
                <div className="loading-box">
                    <p>🔍 Searching AI system...</p>
                </div>
            )}

            {/* ================= AI ANSWER ================= */}
            {answer && (
                <div className="answer-box">
                    <h2>AI Recommendation</h2>
                    <p>{answer}</p>
                </div>
            )}

            {/* ================= RESULTS ================= */}
            <div className="results">

                {results.map((item, i) => (
                    <div key={i} className="card">

                        <h3>{item.file}</h3>

                        <p className="type">
                            Type: {item.type}
                        </p>

                        {item.content && (
                            <p className="content">
                                {item.content}
                            </p>
                        )}

                        {item.path && (
                            <img
                                src={item.path}
                                alt="result"
                                className="result-image"
                            />
                        )}

                        {item.score !== undefined && (
                            <p className="score">
                                Score: {item.score}
                            </p>
                        )}

                    </div>
                ))}

            </div>

        </div>
    );
}

export default Home;