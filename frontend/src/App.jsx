import { useEffect, useState } from "react";
import HeroScene from "./components/HeroScene";

const API_BASE_URL = (
  import.meta.env.VITE_API_BASE_URL || "http://127.0.0.1:8001"
).replace(/\/$/, "");


const agents = [
  {
    icon: "\u{1F697}",
    name: "Traffic Agent",
    type: "TRAFFIC ANALYSIS",
    status: "Online",
    color: "cyan",
    prediction: "HIGH",
    confidence: "91%",
    description:
      "Analyzes traffic density, speed, accidents and road conditions.",
  },
  {
    icon: "\u{1F326}\uFE0F",
    name: "Weather Agent",
    type: "WEATHER RISK",
    status: "Online",
    color: "blue",
    prediction: "MEDIUM",
    confidence: "86%",
    description:
      "Evaluates rainfall, humidity, wind speed and temperature risk.",
  },
  {
    icon: "\u{1F6A8}",
    name: "Emergency Agent",
    type: "EMERGENCY RESPONSE",
    status: "Online",
    color: "red",
    prediction: "HIGH",
    confidence: "94%",
    description:
      "Prioritizes emergency response using multiple risk factors.",
  },
];

function StatusDot({ color = "green" }) {
  return <span className={`status-dot ${color}`} />;
}

function App() {

  const [backendAgents, setBackendAgents] = useState([]);

  const [backendOnline, setBackendOnline] = useState(false);

  const [activePage, setActivePage] = useState("Dashboard");

  const [training, setTraining] = useState(false);

  const [trainingStatus, setTrainingStatus] = useState("not_started");

  const [trainingResults, setTrainingResults] = useState([]);

  const [decisionGenerated, setDecisionGenerated] = useState(false);

  const [trafficPrediction, setTrafficPrediction] = useState("HIGH");

  const [trafficConfidence, setTrafficConfidence] = useState(91);

  const [weatherPrediction, setWeatherPrediction] = useState("MEDIUM");

  const [temperature, setTemperature] = useState(35);

  const [humidity, setHumidity] = useState(90);

  const [rainfall, setRainfall] = useState(80);

  const [windSpeed, setWindSpeed] = useState(45);

  const [weatherConfidence, setWeatherConfidence] = useState(91);

  const [accidentSeverity, setAccidentSeverity] = useState(2);
  const [peopleInvolved, setPeopleInvolved] = useState(5);
  const [trafficLevel, setTrafficLevel] = useState(2);
  const [weatherRisk, setWeatherRisk] = useState(2);

  const [emergencyPrediction, setEmergencyPrediction] = useState("HIGH");

  const [emergencyConfidence, setEmergencyConfidence] = useState(94);

  const [trafficDensity, setTrafficDensity] = useState(90);

  const [averageSpeed, setAverageSpeed] = useState(15);

  const [trafficAccident, setTrafficAccident] = useState(1);

  const [roadCondition, setRoadCondition] = useState(2);

  const [decision, setDecision] = useState(null);

  const [decisionLoading, setDecisionLoading] = useState(false);
  const predictTraffic = async () => {
  try {
    const response = await fetch(
      `${API_BASE_URL}/api/agents/traffic?traffic_density=${trafficDensity}&average_speed=${averageSpeed}&accident=${trafficAccident}&road_condition=${roadCondition}`,
      {
        method: "POST",
      }
    );

    if (!response.ok) {
      throw new Error("Traffic prediction failed");
    }

    const data = await response.json();

    console.log("Traffic Prediction:", data);

    setTrafficPrediction(data.prediction.label);
    setTrafficConfidence(data.prediction.confidence);

  } catch (error) {
    console.error("Traffic API Error:", error);
  }
};

  useEffect(() => {
    let isMounted = true;

    const fetchAgents = async () => {
      try {
        const response = await fetch(`${API_BASE_URL}/api/agents`);

        if (!response.ok) {
          throw new Error("Backend connection failed");
        }

        const data = await response.json();

        if (isMounted) {
          setBackendAgents(data.agents || []);
          setBackendOnline(true);
        }
      } catch (error) {
        console.error("Backend connection error:", error);

        if (isMounted) {
          setBackendOnline(false);
        }
      }
    };

    fetchAgents();
    const intervalId = setInterval(fetchAgents, 5000);

    return () => {
      isMounted = false;
      clearInterval(intervalId);
    };
  }, []);
  useEffect(() => {
  predictTraffic();
  }, []);

  useEffect(() => {
  predictWeather();
  }, []);

  useEffect(() => {
  predictEmergency();
  }, []);

  const startTraining = async () => {
  if (training) return;

  try {
    setTraining(true);

    const response = await fetch(
      `${API_BASE_URL}/api/train`,
      {
        method: "POST",
      }
    );

    if (!response.ok) {
      throw new Error("Federated training failed to start");
    }

    const data = await response.json();

    console.log("Federated Training:", data);

    setTrainingStatus("running");

  } catch (error) {
    console.error("Federated Training Error:", error);
    setTraining(false);
  }
};
const checkTrainingStatus = async () => {
  try {
    const response = await fetch(
      `${API_BASE_URL}/api/training/status`
    );

    if (!response.ok) {
      throw new Error("Training status fetch failed");
    }

    const data = await response.json();

    console.log("Training Status:", data);

    setTrainingStatus(data.status);

    if (data.status === "completed" || data.status === "failed") {
      setTraining(false);
    }
  } catch (error) {
    console.error("Training Status Error:", error);
  }
};
const fetchTrainingResults = async () => {
  try {
    const response = await fetch(
      `${API_BASE_URL}/api/results`
    );

    if (!response.ok) {
      throw new Error("Training results fetch failed");
    }

    const data = await response.json();

    console.log("Federated Results:", data);

    setTrainingResults(data.results || []);
  } catch (error) {
    console.error("Training Results Error:", error);
  }
};
useEffect(() => {
  fetchTrainingResults();
}, []);
useEffect(() => {
  if (trainingStatus !== "running") {
    return;
  }

  const interval = setInterval(() => {
    checkTrainingStatus();
  }, 2000);

  return () => clearInterval(interval);
}, [trainingStatus]);

const predictWeather = async () => {
  console.log("WEATHER FUNCTION CALLED");

  try {
    const response = await fetch(
      `${API_BASE_URL}/api/agents/weather?temperature=${temperature}&humidity=${humidity}&rainfall=${rainfall}&wind_speed=${windSpeed}`,
      {
        method: "POST",
      }
    );

    if (!response.ok) {
      throw new Error("Weather prediction failed");
    }

    const data = await response.json();

    console.log("Weather Prediction:", data);

    setWeatherPrediction(data.prediction.label);
    setWeatherConfidence(data.prediction.confidence);

  } catch (error) {
    console.error("Weather API Error:", error);
  }
};
const predictEmergency = async () => {
  console.log("EMERGENCY FUNCTION CALLED");

  try {
    const response = await fetch(
      `${API_BASE_URL}/api/agents/emergency?accident_severity=${accidentSeverity}&people_involved=${peopleInvolved}&traffic_level=${trafficLevel}&weather_risk=${weatherRisk}`,
      {
        method: "POST",
      }
    );

    if (!response.ok) {
      throw new Error("Emergency prediction failed");
    }

    const data = await response.json();

    console.log("Emergency Prediction:", data);

    setEmergencyPrediction(data.prediction.label);
    setEmergencyConfidence(data.prediction.confidence);

  } catch (error) {
    console.error("Emergency API Error:", error);
  }
};


const generateDecision = async () => {
  try {
    setDecisionLoading(true);

    const response = await fetch(
      `${API_BASE_URL}/api/decision?traffic_result=${trafficPrediction}&weather_result=${weatherPrediction}&emergency_result=${emergencyPrediction}`,
      {
        method: "POST",
      }
    );

    if (!response.ok) {
      throw new Error("Decision generation failed");
    }

    const data = await response.json();

    console.log("Coordinator Decision:", data);

    setDecision(data);
    setDecisionGenerated(true);
  } catch (error) {
    console.error("Coordinator API Error:", error);
  } finally {
    setDecisionLoading(false);
  }
};
const latestTrainingResult =
  trainingResults.length > 0
    ? trainingResults[trainingResults.length - 1]
    : null;

const trainingHistory = trainingResults.map((result) => ({
  round: `Round ${result.round}`,
  loss: Number(result.training_loss.toFixed(3)),
  accuracy: Number((result.evaluation_accuracy * 100).toFixed(1)),
}));

  return (
    <div className="app-shell">

      {/* =====================================================
          NAVBAR
      ===================================================== */}

      <header className="topbar">

        <button
          className="brand"
          onClick={() => setActivePage("Dashboard")}
        >
          <span className="brand-mark">{"\u2726"}</span>

          <span className="brand-text">
            <strong>FMAI</strong>
            <small>FEDERATED INTELLIGENCE</small>
          </span>
        </button>


        <nav className="main-nav">

          {[
            "Dashboard",
            "AI Agents",
            "Federated Learning",
            "Decisions",
            "Results",
          ].map((item) => (
            <button
              key={item}
              className={
                activePage === item
                  ? "nav-item active"
                  : "nav-item"
              }
              onClick={() => setActivePage(item)}
            >
              {item}
            </button>
          ))}

        </nav>


        <div className="system-pill">

          <StatusDot />

          <span>System Online</span>

        </div>

      </header>


      {/* =====================================================
          MAIN CONTENT
      ===================================================== */}

      <main>

        {/* ===================================================
            DASHBOARD
        =================================================== */}

        {activePage === "Dashboard" && (
          <>

            {/* HERO */}

            <section className="hero-section">

              <HeroScene />


              <div className="hero-overlay">

                <div className="eyebrow">

                  <StatusDot color="cyan" />

                  <span>
                    INTELLIGENT FEDERATED AI
                  </span>

                </div>


                <h1>

                  <span className="hero-title-main">
                    Federated Multi-Agent
                  </span>

                  <span className="hero-title-gradient">
                    AI System
                  </span>

                </h1>


                <p className="hero-description">
                  Distributed intelligence for real-time
                  decision making
                </p>


                <div className="hero-status-row">

                  <span>
                    <StatusDot />
                    3 AI Agents
                  </span>

                  <i />

                  <span>
                    Federated Network
                  </span>

                  <i />

                  <span>
                    <StatusDot />
                    Online
                  </span>

                </div>

              </div>

            </section>


            {/* DASHBOARD */}

            <section className="section dashboard-section">

              <div className="section-heading">

                <div>

                  <span className="section-kicker">
                    SYSTEM OVERVIEW
                  </span>

                  <h2>
                    Intelligence at a glance
                  </h2>

                </div>


                <span className="live-label">

                  <StatusDot />

                  LIVE

                </span>

              </div>


              {/* METRICS */}

              <div className="metric-grid">

                <MetricCard
                  value="3"
                  title="Local Agents"
                  description="All systems active"
                />

                <MetricCard
                  value="3"
                  title="FL Rounds"
                  description="Latest training run"
                />

              <MetricCard
                value={
                  latestTrainingResult
                    ? `${(latestTrainingResult.evaluation_accuracy * 100).toFixed(1)}%`
                    : "\u2014"
                }
                title="Global Accuracy"
                description="Latest evaluation"
              />

                <MetricCard
                    value={
                      latestTrainingResult
                        ? latestTrainingResult.training_loss.toFixed(3)
                        : "\u2014"
                    }
                    title="Final Loss"
                    description="Model performance"
                />

              </div>


              {/* AGENTS + TRAINING */}
              <div className="dashboard-agent-area">
                <AgentPanel
                  backendAgents={backendAgents}
                  trafficPrediction={trafficPrediction}
                  trafficConfidence={trafficConfidence}
                  weatherPrediction={weatherPrediction}
                  emergencyPrediction={emergencyPrediction}

                  trafficDensity={trafficDensity}
                  setTrafficDensity={setTrafficDensity}
                  averageSpeed={averageSpeed}
                  setAverageSpeed={setAverageSpeed}
                  trafficAccident={trafficAccident}
                  setTrafficAccident={setTrafficAccident}
                  roadCondition={roadCondition}
                  setRoadCondition={setRoadCondition}
                  predictTraffic={predictTraffic}

                  temperature={temperature}
                  setTemperature={setTemperature}
                  humidity={humidity}
                  setHumidity={setHumidity}
                  rainfall={rainfall}
                  setRainfall={setRainfall}
                  windSpeed={windSpeed}
                  setWindSpeed={setWindSpeed}
                  predictWeather={predictWeather}
                  weatherConfidence={weatherConfidence}
                  emergencyConfidence={emergencyConfidence}
                  accidentSeverity={accidentSeverity}
                  setAccidentSeverity={setAccidentSeverity}
                  peopleInvolved={peopleInvolved}
                  setPeopleInvolved={setPeopleInvolved}
                  trafficLevel={trafficLevel}
                  setTrafficLevel={setTrafficLevel}
                  weatherRisk={weatherRisk}
                  setWeatherRisk={setWeatherRisk}
                  predictEmergency={predictEmergency}
                />
              </div>

              <div className="dashboard-training-area">
                <TrainingPanel
                  training={training}
                  startTraining={startTraining}
                  latestTrainingResult={latestTrainingResult}
                  trainingHistory={trainingHistory}
                />
              </div>

              {/* DECISION */}

              <DecisionPanel
                generated={decisionGenerated}
                generateDecision={generateDecision}
                decision={decision}
                decisionLoading={decisionLoading}

              />

            </section>

          </>
        )}


        {/* ===================================================
            AI AGENTS PAGE
        =================================================== */}

        {activePage === "AI Agents" && (

          <section className="section page-section">

            <PageHeader
              kicker="MULTI-AGENT SYSTEM"
              title="AI Agents"
              description="Three specialized AI agents independently analyze their domain before the coordinator combines their intelligence."
            />

            <AgentPanel
              expanded
              backendAgents={backendAgents}
              trafficPrediction={trafficPrediction}
              trafficConfidence={trafficConfidence}
              weatherPrediction={weatherPrediction}
              weatherConfidence={weatherConfidence}
              emergencyPrediction={emergencyPrediction}
              emergencyConfidence={emergencyConfidence}
              trafficDensity={trafficDensity}
              setTrafficDensity={setTrafficDensity}
              averageSpeed={averageSpeed}
              setAverageSpeed={setAverageSpeed}
              trafficAccident={trafficAccident}
              setTrafficAccident={setTrafficAccident}
              roadCondition={roadCondition}
              setRoadCondition={setRoadCondition}
              predictTraffic={predictTraffic}
              temperature={temperature}
              setTemperature={setTemperature}
              humidity={humidity}
              setHumidity={setHumidity}
              rainfall={rainfall}
              setRainfall={setRainfall}
              windSpeed={windSpeed}
              setWindSpeed={setWindSpeed}
              predictWeather={predictWeather}
              accidentSeverity={accidentSeverity}
              setAccidentSeverity={setAccidentSeverity}
              peopleInvolved={peopleInvolved}
              setPeopleInvolved={setPeopleInvolved}
              trafficLevel={trafficLevel}
              setTrafficLevel={setTrafficLevel}
              weatherRisk={weatherRisk}
              setWeatherRisk={setWeatherRisk}
              predictEmergency={predictEmergency}
            />

          </section>

        )}


        {/* ===================================================
            FEDERATED LEARNING PAGE
        =================================================== */}

        {activePage === "Federated Learning" && (

          <section className="section page-section">

            <PageHeader
              kicker="PRIVACY-PRESERVING AI"
              title="Federated Learning"
              description="Local model training followed by federated aggregation to create a global model."
            />

            <TrainingPanel
              training={training}
              startTraining={startTraining}
              latestTrainingResult={latestTrainingResult}
              trainingHistory={trainingHistory}
              expanded
            />

          </section>

        )}


        {/* ===================================================
            DECISIONS PAGE
        =================================================== */}

        {activePage === "Decisions" && (

          <section className="section page-section">

            <PageHeader
              kicker="COORDINATOR AGENT"
              title="Decision Center"
              description="Combine traffic, weather and emergency intelligence into a single operational priority."
            />

            <DecisionPanel
              generated={decisionGenerated}
              generateDecision={generateDecision}
              decision={decision}
              decisionLoading={decisionLoading}
              expanded
            />

          </section>

        )}


        {/* ===================================================
            RESULTS PAGE
        =================================================== */}

        {activePage === "Results" && (

          <section className="section page-section">

            <PageHeader
              kicker="MODEL PERFORMANCE"
              title="Federated Results"
              description="Latest metrics from the federated learning training process."
            />

            <ResultsPanel results={trainingResults} />

          </section>

        )}

      </main>


      {/* =====================================================
          FOOTER
      ===================================================== */}

      <footer className="footer">

        <span>
          Federated Multi-Agent AI System
        </span>

        <span>
          React {"\u2022"} Three.js {"\u2022"} FastAPI {"\u2022"} Flower {"\u2022"} PyTorch
        </span>

      </footer>

    </div>
  );
}


/* =========================================================
   METRIC CARD
========================================================= */

function MetricCard({
  value,
  title,
  description,
}) {
  return (
    <article className="metric-card">

      <strong>
        {value}
      </strong>

      <span>
        {title}
      </span>

      <small>
        {description}
      </small>

    </article>
  );
}


/* =========================================================
   PAGE HEADER
========================================================= */

function PageHeader({
  kicker,
  title,
  description,
}) {
  return (
    <div className="page-title">

      <span className="section-kicker">
        {kicker}
      </span>

      <h1>
        {title}
      </h1>

      <p>
        {description}
      </p>

    </div>
  );
}


/* =========================================================
   AGENT PANEL
========================================================= */

/* =========================================================
   PROFESSIONAL AGENT PANEL
========================================================= */

function AgentPanel({
  expanded = false,
  backendAgents = [],
  trafficPrediction = "HIGH",
  weatherPrediction = "MEDIUM",
  emergencyPrediction = "HIGH",

  trafficDensity,
  setTrafficDensity,
  averageSpeed,
  setAverageSpeed,
  trafficAccident,
  setTrafficAccident,
  roadCondition,
  setRoadCondition,
  predictTraffic,
  trafficConfidence = 91,

  temperature,
  setTemperature,
  humidity,
  setHumidity,
  rainfall,
  setRainfall,
  windSpeed,
  setWindSpeed,
  predictWeather,
  weatherConfidence = 91,

  accidentSeverity,
  setAccidentSeverity,
  peopleInvolved,
  setPeopleInvolved,
  trafficLevel,
  setTrafficLevel,
  weatherRisk,
  setWeatherRisk,
  predictEmergency,
  emergencyConfidence = 94,
}) {
  return (
    <div
      className={
        expanded
          ? "panel expanded agent-network-panel"
          : "panel agent-network-panel"
      }
    >

      {/* PANEL HEADER */}

      <div className="panel-header">

        <div>

          <span className="section-kicker">
            LOCAL INTELLIGENCE
          </span>

          <h3>
            Agent Network
          </h3>

        </div>

        <span className="panel-badge">

          <StatusDot />

          3 ACTIVE

        </span>

      </div>


      {/* AGENT CARDS */}

      <div className="agent-grid">

        {agents.map((agent) => {
          const backendAgent = backendAgents.find(
            (item) => item.name === agent.name
          );

          const isOnline =
              backendAgent?.status === "active";

          return (

          <article
            className={`agent-card ${agent.color}`}
            key={agent.name}
          >

            {/* CARD TOP */}

            <div className="agent-card-top">

              <div className="agent-card-icon">
                {agent.icon}
              </div>

            <div className="agent-card-status">
              <StatusDot />
              <span>
                {isOnline ? "ONLINE" : "OFFLINE"}
              </span>
            </div>

            </div>


            {/* NAME */}

            <div className="agent-card-name">

              <h4>
                {agent.name}
              </h4>

              <span>
                {agent.type}
              </span>

            </div>


            {/* DESCRIPTION */}

            <p className="agent-card-description">
              {agent.description}
            </p>

            {/* TRAFFIC INPUT FORM */}

            {agent.name === "Traffic Agent" && (

              <div className="traffic-input-form">

                <div className="traffic-input-group">

                  <label>
                    Traffic Density
                  </label>

                  <input
                    type="number"
                    value={trafficDensity}
                    onChange={(e) =>
                      setTrafficDensity(Number(e.target.value))
                    }
                    min="0"
                    max="100"
                  />

                </div>


                <div className="traffic-input-group">

                  <label>
                    Average Speed
                  </label>

                  <input
                    type="number"
                    value={averageSpeed}
                    onChange={(e) =>
                      setAverageSpeed(Number(e.target.value))
                    }
                    min="0"
                    max="150"
                  />

                </div>


                <div className="traffic-input-group">

                  <label>
                    Accident
                  </label>

                  <input
                    type="number"
                    value={trafficAccident}
                    onChange={(e) =>
                      setTrafficAccident(Number(e.target.value))
                    }
                    min="0"
                    max="1"
                  />

                </div>


                <div className="traffic-input-group">

                  <label>
                    Road Condition
                  </label>

                  <input
                    type="number"
                    value={roadCondition}
                    onChange={(e) =>
                      setRoadCondition(Number(e.target.value))
                    }
                    min="0"
                    max="2"
                  />

                </div>
                <button
                  type="button"
                  className="secondary-button traffic-predict-button"
                  onClick={() => {
                    console.log("Predict Traffic button clicked");
                    predictTraffic();
                  }}
                >
                  PREDICT TRAFFIC
                </button>


              </div>


            )}
            {agent.name === "Weather Agent" && (

              <div className="traffic-input-form">

                <div className="traffic-input-group">

                  <label>
                    Temperature
                  </label>

                  <input
                    type="number"
                    value={temperature}
                    onChange={(e) =>
                      setTemperature(Number(e.target.value))
                    }
                  />

                </div>


                <div className="traffic-input-group">

                  <label>
                    Humidity
                  </label>

                  <input
                    type="number"
                    value={humidity}
                    onChange={(e) =>
                      setHumidity(Number(e.target.value))
                    }
                    min="0"
                    max="100"
                  />

                </div>


                <div className="traffic-input-group">

                  <label>
                    Rainfall
                  </label>

                  <input
                    type="number"
                    value={rainfall}
                    onChange={(e) =>
                      setRainfall(Number(e.target.value))
                    }
                    min="0"
                  />

                </div>


                <div className="traffic-input-group">

                  <label>
                    Wind Speed
                  </label>

                  <input
                    type="number"
                    value={windSpeed}
                    onChange={(e) =>
                      setWindSpeed(Number(e.target.value))
                    }
                    min="0"
                  />

                </div>


                <button
                  type="button"
                  className="secondary-button traffic-predict-button"
                  onClick={() => {
                    console.log("Predict Weather button clicked");
                    predictWeather();
                  }}
                >
                  PREDICT WEATHER
                </button>

              </div>

            )}
            {agent.name === "Emergency Agent" && (

              <div className="traffic-input-form">

                <div className="traffic-input-group">

                  <label>
                    Accident Severity
                  </label>

                  <input
                    type="number"
                    value={accidentSeverity}
                    onChange={(e) =>
                      setAccidentSeverity(Number(e.target.value))
                    }
                    min="0"
                    max="2"
                  />

                </div>


                <div className="traffic-input-group">

                  <label>
                    People Involved
                  </label>

                  <input
                    type="number"
                    value={peopleInvolved}
                    onChange={(e) =>
                      setPeopleInvolved(Number(e.target.value))
                    }
                    min="0"
                  />

                </div>


                <div className="traffic-input-group">

                  <label>
                    Traffic Level
                  </label>

                  <input
                    type="number"
                    value={trafficLevel}
                    onChange={(e) =>
                      setTrafficLevel(Number(e.target.value))
                    }
                    min="0"
                    max="2"
                  />

                </div>


                <div className="traffic-input-group">

                  <label>
                    Weather Risk
                  </label>

                  <input
                    type="number"
                    value={weatherRisk}
                    onChange={(e) =>
                      setWeatherRisk(Number(e.target.value))
                    }
                    min="0"
                    max="2"
                  />

                </div>


                <button
                  type="button"
                  className="secondary-button traffic-predict-button"
                  onClick={() => {
                    console.log("Predict Emergency button clicked");
                    predictEmergency();
                  }}
                >
                  PREDICT EMERGENCY
                </button>

              </div>

            )}


            {/* PREDICTION */}

            <div className="agent-prediction">

              <div>

                <small>
                  CURRENT PREDICTION
                </small>

                <strong>
                  {agent.name === "Traffic Agent"
                    ? trafficPrediction
                    : agent.name === "Weather Agent"
                      ? weatherPrediction
                      : agent.name === "Emergency Agent"
                        ? emergencyPrediction
                        : agent.prediction}
                  </strong>

              </div>

              <div className="confidence">

                <small>
                  CONFIDENCE
                </small>

                <strong>
                  {agent.type === "TRAFFIC ANALYSIS"
                    ? `${trafficConfidence}%`
                    : agent.type === "WEATHER RISK"
                      ? `${weatherConfidence}%`
                      : agent.type === "EMERGENCY RESPONSE"
                        ? `${emergencyConfidence}%`
                        : agent.confidence}
                </strong>

              </div>

            </div>


            {/* FEATURES */}

            <div className="agent-features">

              <span>
                Local Dataset
              </span>

              <span>
                ML Model
              </span>

              <span>
                Federated
              </span>

            </div>

          </article>

        );
})}

      </div>


      {/* NETWORK FOOTER */}

      <div className="network-footer">

        <div className="network-line">

          <span className="network-pulse" />

          <span>
            Local inference active
          </span>

        </div>

        <span>
          Awaiting global aggregation
        </span>

      </div>

    </div>
  );
}

/* =========================================================
   FEDERATED TRAINING PANEL
========================================================= */

function TrainingPanel({
  training,
  startTraining,
  expanded = false,
  latestTrainingResult,
  trainingHistory = [],
}) {
  return (
    <div
      className={
        expanded
          ? "panel expanded"
          : "panel"
      }
    >

      <div className="panel-header">

        <div>

          <span className="section-kicker">
            PRIVACY-PRESERVING AI
          </span>

          <h3>
            Federated Training
          </h3>

        </div>

        <span className="round-badge">
          3 ROUNDS
        </span>

      </div>


      <div className="training-visual">

        <div
          className={
            training
              ? "training-orb running"
              : "training-orb"
          }
        >
          <span>
            FL
          </span>
        </div>


        <div className="training-copy">

          <strong>
            {training
              ? "Training in progress..."
              : "Global model ready"
            }
          </strong>

          <p>
            {training
              ? "Local clients are training and sending model updates."
              : "3 clients \u2022 FedAvg \u2022 PyTorch MLP"
            }
          </p>

        </div>

      </div>


      <div className="progress-line">
        <span
           className={training ? "progress-running" : "progress-complete"}
        />
      </div>


      <div className="training-stats">

        <span>
          <b>3</b>
          Clients
        </span>

        <span>
          <b>3</b>
          Rounds
        </span>

        <span>
          <b>
            {latestTrainingResult
              ? latestTrainingResult.training_loss.toFixed(3)
              : "\u2014"}
          </b>
          Loss
        </span>

        <span>
          <b>
            {latestTrainingResult
              ? `${(latestTrainingResult.evaluation_accuracy * 100).toFixed(1)}%`
              : "\u2014"}
          </b>
          Accuracy
        </span>

      </div>


      {trainingHistory.length > 0 && (

        <div className="training-history">

          <span className="section-kicker">
            TRAINING HISTORY
          </span>


          {trainingHistory.map((result) => (

            <div
              className="training-history-row"
              key={result.round}
            >

              <span>
                {result.round}
              </span>

              <span>
                Loss: <b>{result.loss}</b>
              </span>

              <span>
                Accuracy: <b>{result.accuracy}%</b>
              </span>

            </div>

          ))}

        </div>

      )}


      <button
        className="primary-button"
        onClick={startTraining}
        disabled={training}
      >

        {training
          ? "TRAINING..."
          : "START FEDERATED TRAINING"
        }

      </button>

    </div>
  );
}
/* =========================================================
   DECISION PANEL
========================================================= */

function DecisionPanel({
  generated,
  generateDecision,
  decision,
  decisionLoading,
  expanded = false,
}) {
  return (
    <div
      className={
        expanded
          ? "decision-panel expanded"
          : "decision-panel"
      }
    >

      <div className="decision-copy">

        <span className="section-kicker">
          COORDINATOR AGENT
        </span>

        <h3>
          Real-Time Decision
        </h3>

        <p>
          Weighted intelligence from all local
          agents is converted into one operational
          priority.
        </p>


        <div className="decision-inputs">

          <span>
            <b>Traffic</b>
            {decision?.traffic || "HIGH"}
          </span>

          <span>
            <b>Weather</b>
            {decision?.weather || "HIGH"}
          </span>

          <span>
            <b>Emergency</b>
            {decision?.emergency || "HIGH"}
          </span>

        </div>

      </div>


      <div className="decision-result">

        <small>
          {generated
            ? "FINAL PRIORITY"
            : "STATUS"
          }
        </small>


        <strong>
          {generated && decision
            ? decision.priority
            : "READY"
          }
        </strong>


        <p>
          {generated && decision
            ? decision.recommendation
            : "Run coordinator analysis to generate a final decision."
          }
        </p>


        <button
          className="secondary-button"
          onClick={generateDecision}
          disabled={decisionLoading}
        >
          {decisionLoading
            ? "GENERATING..."
            : generated
              ? "DECISION GENERATED"
              : "GENERATE DECISION"
          }
        </button>

      </div>

    </div>
  );
}
/* =========================================================
   RESULTS PANEL
========================================================= */

function ResultsPanel({ results }) {
  const rows = results.map((result) => [
    `Round ${result.round}`,
    Number(result.training_loss).toFixed(3),
    `${(Number(result.training_accuracy) * 100).toFixed(2)}%`,
    `${(Number(result.evaluation_accuracy) * 100).toFixed(2)}%`,
  ]);

  return (
    <div className="panel">
      <div className="panel-header">
        <div>
          <span className="section-kicker">LATEST RUN</span>
          <h3>Federated Metrics</h3>
        </div>

        <span className="panel-badge">
          <StatusDot />
          {rows.length > 0 ? "COMPLETED" : "NO RESULTS"}
        </span>
      </div>

      <div className="table-wrap">
        <table>
          <thead>
            <tr>
              <th>ROUND</th>
              <th>TRAINING LOSS</th>
              <th>TRAINING ACCURACY</th>
              <th>EVALUATION ACCURACY</th>
            </tr>
          </thead>
          <tbody>
            {rows.length > 0 ? (
              rows.map((row) => (
                <tr key={row[0]}>
                  {row.map((cell, index) => (
                    <td key={index}>{cell}</td>
                  ))}
                </tr>
              ))
            ) : (
              <tr>
                <td colSpan="4">No federated training results available yet.</td>
              </tr>
            )}
          </tbody>
        </table>
      </div>
    </div>
  );
}


export default App;
