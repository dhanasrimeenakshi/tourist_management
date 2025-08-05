import React, { useState } from 'react';
import axios from 'axios';

function Reviews() {
  const [destinationId, setDestinationId] = useState('');
  const [rating, setRating] = useState(5);
  const [comment, setComment] = useState('');

  const handleReview = async () => {
    try {
      await axios.post('http://localhost:8000/reviews/add-review', {
        destination_id: Number(destinationId),
        rating,
        comment,
      });
      alert('Review submitted');
    } catch (err) {
      alert('Failed to submit review');
    }
  };

  return (
    <div>
      <h2>Leave a Review</h2>
      <input placeholder="Destination ID" onChange={e => setDestinationId(e.target.value)} /><br/>
      <select value={rating} onChange={e => setRating(Number(e.target.value))}>
        {[1, 2, 3, 4, 5].map(num => <option key={num} value={num}>{num}</option>)}
      </select><br/>
      <textarea placeholder="Your Comment" onChange={e => setComment(e.target.value)} /><br/>
      <button onClick={handleReview}>Submit</button>
    </div>
  );
}

export default Reviews;
