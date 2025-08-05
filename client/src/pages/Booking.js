
import React, { useState } from 'react';
import axios from 'axios';

function Booking() {
  const [destination, setDestination] = useState('');
  const [hotel, setHotel] = useState('');
  const [guide, setGuide] = useState('');
  const [food, setFood] = useState('');

  const handleBooking = async () => {
    try {
      const res = await axios.post('http://localhost:8000/bookings/book', {
        destination,
        hotel,
        guide,
        food,
      });
      alert(res.data.msg);
    } catch (err) {
      alert('Booking failed');
    }
  };

  return (
    <div>
      <h2>Book Your Trip</h2>
      <input placeholder="Destination" onChange={e => setDestination(e.target.value)} /><br/>
      <input placeholder="Hotel" onChange={e => setHotel(e.target.value)} /><br/>
      <input placeholder="Guide" onChange={e => setGuide(e.target.value)} /><br/>
      <input placeholder="Food" onChange={e => setFood(e.target.value)} /><br/>
      <button onClick={handleBooking}>Book</button>
    </div>
  );
}

export default Booking;
