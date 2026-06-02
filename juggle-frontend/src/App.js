import React, { useState, useEffect } from 'react';
import { fetchBatteries } from './api';
import { AreaChart, Area, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';

function App() {
  const [batteries, setBatteries] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
// بەشی یەکەم: کاتێک داتا لە API دەهێنیت
fetchBatteries().then(response => {
  const limitedData = response.data.map(battery => ({
    ...battery,
    telemetry: battery.telemetry.slice(-20) // لێرە تەنها ٢٠ی کۆتایی وەربگرە
  }));
  setBatteries(limitedData);
  setLoading(false);
});

    // ٢. دروستکردنی پەیوەندی سۆکێت (WebSocket Connection)
    const socket = new WebSocket('ws://127.0.0.1:8000/ws/batteries/');

    socket.onmessage = (event) => {
      const newData = JSON.parse(event.data);
      console.log("New data from Socket:", newData);

      // نوێکردنەوەی ستەیتەکە بەبێ ڕیفریش کردنی لاپەڕەکە
      setBatteries(prevBatteries => {
        return prevBatteries.map(battery => {
          if (battery.serial_number === newData.serial_number) {
            return {
              ...battery,
              telemetry: [...battery.telemetry, {
                voltage: newData.voltage,
                temperature: newData.temperature,
                timestamp: new Date().toISOString()
              }].slice(-20) // تەنها ٢٠ داتای نوێ لە هەر باترییەوە پاشکەوت دەکات;
            };
          }
          return battery;
        });
      });
    };

    socket.onclose = () => console.log("WebSocket Disconnected");

    return () => socket.close();
  }, []);

  if (loading) return (
    <div style={{ display: 'flex', justifyContent: 'center', alignItems: 'center', height: '100vh', backgroundColor: '#f4f7f6' }}>
      <h2 style={{ color: '#0052cc', fontFamily: 'Arial' }}>Loading Juggle Energy Dashboard...</h2>
    </div>
  );

  return (
    <div style={{ backgroundColor: '#f0f2f5', minHeight: '100vh', padding: '40px', fontFamily: '"Segoe UI", Roboto, sans-serif' }}>
      
      {/* Header */}
      <header style={{ marginBottom: '40px', borderBottom: '3px solid #0052cc', paddingBottom: '15px', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
        <h1 style={{ color: '#0052cc', margin: 0, fontSize: '2.2rem' }}>
          Juggle Energy <span style={{ fontWeight: 'lighter', color: '#555' }}>| Live Battery Monitor</span>
        </h1>
        <div style={{ color: '#666', fontSize: '0.9rem' }}>
          System Status: <span style={{ color: '#2ecc71', fontWeight: 'bold' }}>● Operational</span>
        </div>
      </header>

      {/* Grid for Battery Cards */}
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(450px, 1fr))', gap: '25px' }}>
        {batteries.map(battery => {
          // دۆزینەوەی دوایین داتای نێردراو بۆ ئەم باترییە
          const latestData = battery.telemetry.length > 0 ? battery.telemetry[battery.telemetry.length - 1] : null;
          
          // مەرجەکانی هۆشداری (Alert Logic)
          const isLowVoltage = latestData && latestData.voltage < 46;
          const isHighTemp = latestData && latestData.temperature > 40;
          const isCritical = isLowVoltage || isHighTemp;

          return (
            <div key={battery.id} style={{ 
              backgroundColor: isCritical ? '#fff5f5' : '#fff', 
              borderRadius: '20px', 
              padding: '30px', 
              boxShadow: isCritical ? '0 10px 30px rgba(255, 77, 79, 0.15)' : '0 4px 20px rgba(0,0,0,0.06)', 
              border: isCritical ? '2px solid #ff4d4f' : '1px solid #e1e4e8',
              transition: 'all 0.4s ease'
            }}>
              
              {/* Card Title & Status Badge */}
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '20px' }}>
                <h2 style={{ margin: 0, color: '#2c3e50', fontSize: '1.5rem' }}>SN: {battery.serial_number}</h2>
                <span style={{ 
                  backgroundColor: isCritical ? '#ff4d4f' : '#2ecc71', 
                  color: '#fff', 
                  padding: '6px 16px', 
                  borderRadius: '25px', 
                  fontSize: '0.75rem', 
                  fontWeight: 'bold',
                  letterSpacing: '1px'
                }}>
                  {isCritical ? '⚠️ MAINTENANCE REQUIRED' : '✅ HEALTHY'}
                </span>
              </div>

              {/* Technical Stats Boxes */}
              <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '20px', marginBottom: '30px' }}>
                <div style={{ background: isCritical && isLowVoltage ? '#ffdce0' : '#f8f9fa', padding: '20px', borderRadius: '12px', textAlign: 'center' }}>
                  <small style={{ color: '#7f8c8d', display: 'block', marginBottom: '5px', fontWeight: 'bold' }}>VOLTAGE</small>
                  <div style={{ fontSize: '2rem', fontWeight: 'bold', color: isLowVoltage ? '#ff4d4f' : '#2ecc71' }}>
                    {latestData ? `${latestData.voltage} V` : '--'}
                  </div>
                </div>
                <div style={{ background: isCritical && isHighTemp ? '#ffdce0' : '#f8f9fa', padding: '20px', borderRadius: '12px', textAlign: 'center' }}>
                  <small style={{ color: '#7f8c8d', display: 'block', marginBottom: '5px', fontWeight: 'bold' }}>TEMP</small>
                  <div style={{ fontSize: '2rem', fontWeight: 'bold', color: isHighTemp ? '#ff4d4f' : '#e67e22' }}>
                    {latestData ? `${latestData.temperature} °C` : '--'}
                  </div>
                </div>
              </div>

              {/* Info Details */}
              <div style={{ marginBottom: '25px', padding: '0 5px' }}>
                <p style={{ margin: '8px 0', color: '#555' }}>📍 <strong>Location:</strong> {battery.location}</p>
                <p style={{ margin: '8px 0', color: '#555' }}>👤 <strong>Customer:</strong> {battery.customer_name}</p>
              </div>

              {/* Chart Section */}
              <h4 style={{ color: '#34495e', borderTop: '1px solid #eee', paddingTop: '20px', marginBottom: '15px', fontSize: '1rem' }}>Live Performance History</h4>
              <div style={{ width: '100%', height: 220 }}>
                <ResponsiveContainer>
                  <AreaChart data={battery.telemetry}>
                    <defs>
                      <linearGradient id={`colorVolt-${battery.id}`} x1="0" y1="0" x2="0" y2="1">
                        <stop offset="5%" stopColor={isCritical ? '#ff4d4f' : '#0052cc'} stopOpacity={0.3}/>
                        <stop offset="95%" stopColor={isCritical ? '#ff4d4f' : '#0052cc'} stopOpacity={0}/>
                      </linearGradient>
                    </defs>
                    <CartesianGrid strokeDasharray="3 3" vertical={false} stroke="#eee" />
                    <XAxis dataKey="timestamp" hide={true} />
                    <YAxis domain={['auto', 'auto']} stroke="#95a5a6" fontSize={11} />
                    <Tooltip 
                      contentStyle={{ borderRadius: '12px', border: 'none', boxShadow: '0 5px 15px rgba(0,0,0,0.1)' }}
                    />
                    <Area 
                      type="monotone" 
                      dataKey="voltage" 
                      stroke={isCritical ? '#ff4d4f' : '#0052cc'} 
                      strokeWidth={3} 
                      fillOpacity={1} 
                      fill={`url(#colorVolt-${battery.id})`} 
                    />
                  </AreaChart>
                </ResponsiveContainer>
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
}

export default App;