// ChartComponent.jsx
import React, { useEffect, useState } from 'react';
import { Line } from 'react-chartjs-2';
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend,
} from 'chart.js';

// Register the necessary components for Chart.js
ChartJS.register(
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend
);

function ChartComponent({ newCpuValue }) {
  const [chartData, setChartData] = useState({
    labels: [],
    datasets: [{
      label: 'CPU Usage (%)',
      data: [],
      borderColor: 'rgba(75, 192, 192, 1)',
      fill: false,
      tension: 0.1,
    }]
  });

  useEffect(() => {
    // When newCpuValue updates, add the new value and timestamp.
    setChartData(prev => {
      const newLabel = new Date().toLocaleTimeString();
      const newLabels = [...prev.labels, newLabel].slice(-10);
      const newData = [...prev.datasets[0].data, newCpuValue].slice(-10);
      return {
        labels: newLabels,
        datasets: [{
          ...prev.datasets[0],
          data: newData,
        }]
      };
    });
  }, [newCpuValue]);

  const options = {
    responsive: true,
    plugins: {
      legend: { position: 'top' },
      title: { display: true, text: 'CPU Usage Over Time' },
    },
  };

  return <Line data={chartData} options={options} />;
}

export default ChartComponent;
