import React from 'react';
import { YogaPose } from '../../types';
import GlassCard from '../common/GlassCard';
import { motion } from 'framer-motion';

interface PoseCardProps {
  pose: YogaPose;
  onSelect: (pose: YogaPose) => void;
}

const PoseCard: React.FC<PoseCardProps> = ({ pose, onSelect }) => {
  const handle3DModelClick = (e: React.MouseEvent) => {
    e.stopPropagation(); // Prevent the card's onClick from firing
    onSelect(pose);
  };

  return (
    <GlassCard 
      onClick={() => onSelect(pose)}
      className="flex flex-col text-center items-center p-4 h-full cursor-pointer hover:scale-105 !overflow-hidden"
    >
      {/* Image container with hover effect */}
      <motion.div
        className="relative w-full h-40 bg-white/30 rounded-lg mb-4 flex items-center justify-center overflow-hidden shadow-inner"
        whileHover="hover"
      >
        <motion.img
          src={pose.imageUrl}
          alt={pose.name}
          className="w-full h-full object-cover"
          variants={{
            rest: { scale: 1 },
            hover: { scale: 1.1 },
          }}
          transition={{ duration: 0.3 }}
        />
        {/* Overlay and Button */}
        <motion.div
          className="absolute inset-0 flex items-center justify-center"
          initial="rest"
          variants={{
            hover: { opacity: 1 },
            rest: { opacity: 0 },
          }}
          transition={{ duration: 0.3 }}
        >
          <div className="absolute inset-0 bg-black/50"></div>
          <motion.button
            onClick={handle3DModelClick}
            className="relative z-10 bg-accent text-white font-semibold py-2 px-4 rounded-lg hover:bg-opacity-90 transition-colors"
            variants={{
              rest: { y: 20, opacity: 0 },
              hover: { y: 0, opacity: 1 },
            }}
            transition={{ duration: 0.3, delay: 0.1 }}
          >
            Watch 3D Model
          </motion.button>
        </motion.div>
      </motion.div>

      {/* Text content */}
      <div className="flex-grow">
        <h3 className="text-lg font-bold text-text-heading">{pose.name}</h3>
        <p className="text-sm font-semibold text-accent mb-2">{pose.sanskritName}</p>
        <p className="text-xs text-text-body">{pose.description}</p>
      </div>
    </GlassCard>
  );
};

export default PoseCard;