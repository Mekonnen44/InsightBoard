import { useState, useEffect } from 'react';
import { Bar } from 'recharts';

const ChartDisplay = ({ data }) => {
  const [chartData, setChartData] = useState([]);

  useEffect(() => {
    // Assuming data is processed and passed to the component
    const formattedData = data.map(d => ({ name: d.column, value: d.count }));
    setChartData(formattedData);
  }, [data]);

  return (
    <div>
      <h2>Chart Display</h2>
      {chartData.length > 0 ? (
        <Bar data={chartData} dataKey="value" />
      ) : (
        <p>No data to display</p>
      )}
    </div>
  );
};

export default ChartDisplay;