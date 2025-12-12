import React from 'react';
import './TaglineSection.css';

const TaglineSection = () => {
  return (
    <div className="tagline-card">
      <div className="tagline-content">
        <h3>📦 Simple Inventory. Smart Tracking.</h3>
        <p>
          Manage your products effortlessly — add, update, search, and track your stock
          all in one place with real-time insights.
        </p>

        <div className="company-badge">
          <span className="powered-by">Inventory System by</span>
          <span className="company-name">ProdTrack</span>
        </div>
      </div>
    </div>
  );
};

export default TaglineSection;
