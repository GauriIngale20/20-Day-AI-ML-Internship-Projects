function StatsCards({ result }) {
  if (!result) return null;

  const stats = [
    {
      label: "Total Objects",
      value: result.total_objects ?? 0,
      description: "Objects identified",
      icon: "◈",
    },
    {
      label: "Inference Time",
      value: `${result.inference_time_ms ?? 0} ms`,
      description: "AI processing time",
      icon: "◷",
    },
    {
      label: "Unique Classes",
      value: new Set(
        (result.detections || []).map((item) => item.class_name)
      ).size,
      description: "Different object types",
      icon: "▦",
    },
  ];

  return (
    <div className="stats-grid">
      {stats.map((stat) => (
        <div className="stat-card" key={stat.label}>
          <div className="stat-top">
            <span>{stat.label}</span>
            <span className="stat-icon">{stat.icon}</span>
          </div>

          <h2>{stat.value}</h2>

          <p>{stat.description}</p>
        </div>
      ))}
    </div>
  );
}

export default StatsCards;
