import React, { useState } from "react";

export default function WorkTracker() {
  const [name, setName] = useState("");
  const [location, setLocation] = useState("oficina");
  const [logs, setLogs] = useState([]);

  const handleCheckIn = () => {
    const timestamp = new Date().toLocaleString();
    setLogs([...logs, { name, location, action: "Entrada", timestamp }]);
  };

  const handleCheckOut = () => {
    const timestamp = new Date().toLocaleString();
    setLogs([...logs, { name, location, action: "Salida", timestamp }]);
  };

  return (
    <div className="p-4 max-w-xl mx-auto bg-white rounded shadow">
      <h1 className="text-xl font-bold mb-4">Registro de Jornada</h1>

      <input
        type="text"
        placeholder="Nombre"
        value={name}
        onChange={(e) => setName(e.target.value)}
        className="w-full p-2 border rounded mb-2"
      />

      <select
        value={location}
        onChange={(e) => setLocation(e.target.value)}
        className="w-full p-2 border rounded mb-4"
      >
        <option value="oficina">Oficina</option>
        <option value="remoto">Remoto</option>
        <option value="cliente">Cliente</option>
        <option value="otro">Otro</option>
      </select>

      <div className="flex gap-2 mb-4">
        <button onClick={handleCheckIn} className="bg-green-500 text-white px-4 py-2 rounded">
          Entrada
        </button>
        <button onClick={handleCheckOut} className="bg-red-500 text-white px-4 py-2 rounded">
          Salida
        </button>
      </div>

      <div>
        <h2 className="text-lg font-semibold mb-2">Registros</h2>
        <ul className="space-y-2">
          {logs.map((log, index) => (
            <li key={index} className="p-2 border rounded">
              <strong>{log.name}</strong> marcó <strong>{log.action}</strong> en <em>{log.location}</em> a las {log.timestamp}
            </li>
          ))}
        </ul>
      </div>
    </div>
  );
}
