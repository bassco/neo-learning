import React from "react";
import PropTypes from "prop-types";

/**
 * A reusable button component with variant support.
 */
export default function Button({
  children,
  variant = "primary",
  size = "medium",
  disabled = false,
  onClick,
}) {
  const baseStyles = {
    border: "none",
    borderRadius: "4px",
    cursor: disabled ? "not-allowed" : "pointer",
    fontWeight: 600,
    transition: "background-color 0.2s ease",
  };

  const sizeStyles = {
    small: { padding: "4px 8px", fontSize: "12px" },
    medium: { padding: "8px 16px", fontSize: "14px" },
    large: { padding: "12px 24px", fontSize: "16px" },
  };

  const variantStyles = {
    primary: { backgroundColor: "#3b82f6", color: "#ffffff" },
    secondary: { backgroundColor: "#6b7280", color: "#ffffff" },
    danger: { backgroundColor: "#ef4444", color: "#ffffff" },
    ghost: { backgroundColor: "transparent", color: "#3b82f6", border: "1px solid #3b82f6" },
  };

  const style = {
    ...baseStyles,
    ...sizeStyles[size],
    ...variantStyles[variant],
    ...(disabled && { opacity: 0.5 }),
  };

  return (
    <button style={style} disabled={disabled} onClick={onClick}>
      {children}
    </button>
  );
}

Button.propTypes = {
  children: PropTypes.node.isRequired,
  variant: PropTypes.oneOf(["primary", "secondary", "danger", "ghost"]),
  size: PropTypes.oneOf(["small", "medium", "large"]),
  disabled: PropTypes.bool,
  onClick: PropTypes.func,
};
