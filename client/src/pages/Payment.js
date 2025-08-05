import React, { useState } from 'react';
import axios from 'axios';

function Payment() {
  const [userId, setUserId] = useState('');
  const [cardNumber, setCardNumber] = useState('');
  const [expiry, setExpiry] = useState('');
  const [cvv, setCvv] = useState('');

  const handlePayment = async () => {
    try {
      await axios.post('http://localhost:8000/payments/pay', {
        user_id: Number(userId),
        card_number: cardNumber,
        expiry_date: expiry,
        cvv: cvv
      });
      alert('Payment successful');
    } catch (err) {
      alert('Payment failed');
    }
  };

  return (
    <div>
      <h2>Payment (Placeholder)</h2>
      <input placeholder="User ID" onChange={e => setUserId(e.target.value)} /><br />
      <input placeholder="Card Number" onChange={e => setCardNumber(e.target.value)} /><br />
      <input placeholder="MM/YY" onChange={e => setExpiry(e.target.value)} /><br />
      <input placeholder="CVV" onChange={e => setCvv(e.target.value)} /><br />
      <button onClick={handlePayment}>Pay Now</button>
    </div>
  );
}

export default Payment;

