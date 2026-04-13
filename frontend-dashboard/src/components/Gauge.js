import React, { useEffect, useRef } from 'react';
import { RadialGauge } from 'canvas-gauges';

const Gauge = ({ value, title, max, units, color, size = 200 }) => {
  const canvasRef = useRef(null);
  const gaugeRef = useRef(null);

  useEffect(() => {
    // Configuración técnica y estética
    gaugeRef.current = new RadialGauge({
      renderTo: canvasRef.current,
      width: size,     // Tamaño dinámico
      height: size,    // Tamaño dinámico
      units: units,
      title: title,
      minValue: 0,
      maxValue: max,
      
      // Estética de tablero de fibra de carbono
      colorPlate: '#161b22',
      colorMajorTicks: '#f5f5f5',
      colorMinorTicks: '#666',
      colorTitle: '#999',
      colorUnits: '#666',
      colorNumbers: '#eee',
      colorNeedle: color || '#e10600',
      colorNeedleEnd: color || '#e10600',
      
      // Marcadores de peligro (Zona Roja)
      highlights: [
        { from: max * 0.8, to: max, color: 'rgba(225, 6, 0, 0.3)' }
      ],
      
      // Aguja y Bordes
      borderShadowWidth: 0,
      borders: false,
      needleType: 'arrow',
      needleWidth: 3,
      needleCircleSize: 7,
      needleCircleOuter: true,
      needleCircleInner: false,
      
      // Caja de valor digital
      valueBox: true,
      fontValueSize: 35,
      colorValueBoxRect: '#1a1d23',
      colorValueText: '#fff',
      
      // Animación fluida para telemetría
      animationRule: 'linear',
      animationDuration: 150
    }).draw();

    // Limpieza al desmontar
    return () => {
      if (gaugeRef.current) {
        gaugeRef.current.destroy();
      }
    };
  }, [size, max, title, units, color]);

  // Actualización de la aguja sin redibujar todo el canvas
  useEffect(() => {
    if (gaugeRef.current) {
      gaugeRef.current.value = value;
    }
  }, [value]);

  return <canvas ref={canvasRef} />;
};

export default Gauge;