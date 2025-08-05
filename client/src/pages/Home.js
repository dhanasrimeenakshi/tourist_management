import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';

function Home() {
  const [message, setMessage] = useState('');

  useEffect(() => {
    fetch('http://127.0.0.1:8000/')
      .then(res => res.json())
      .then(data => setMessage(data.message))
      .catch(err => {
        console.error("Backend not responding:", err);
        setMessage("Unable to connect to backend");
      });
  }, []);

  return (
    <div>
      <h1>Welcome to Global Tourist Management</h1>

      {/* Displaying backend message */}
      <p style={{ color: "green", fontWeight: "bold" }}>{message}</p>

      <nav>
        <Link to="/login">Login</Link> |{' '}
        <Link to="/signup">Signup</Link> |{' '}
        <Link to="/book">Book Now</Link> |{' '}
        <Link to="/payment">Payment</Link> |{' '}
        <Link to="/reviews">Review</Link> |{' '}
      </nav>
    </div>
  );
}

export default Home;
