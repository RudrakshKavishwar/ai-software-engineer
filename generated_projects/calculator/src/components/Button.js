import React from 'react';
import PropTypes from 'prop-types';

const Button = ({ onClick, children, className = '' }) => {
  return (
    <button
      className={`calculator-button ${className}`}
      onClick={onClick}
    >
      {children}
    </button>
  );
};

Button.propTypes = {
  onClick: PropTypes.func.isRequired,
  children: PropTypes.node.isRequired,
  className: PropTypes.string
};

export default Button;