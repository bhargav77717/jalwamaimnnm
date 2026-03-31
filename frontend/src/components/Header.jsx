import React from 'react';
import { Button } from './ui/button';

const Header = () => {
  const registerLink = 'https://www.jaiclub37.com/#/register?invitationCode=22188109813';

  const handleButtonClick = () => {
    window.open(registerLink, '_blank', 'noopener,noreferrer');
  };

  return (
    <header className="sticky top-0 z-50 bg-black/90 backdrop-blur-md shadow-lg border-b border-gray-800">
      <div className="container mx-auto px-4 py-4">
        <div className="flex items-center justify-between">
          <div className="flex items-center">
            <img
              src="https://jalwaaamazingg.site.pro/gallery/assets-img-logo.png?ts=1770386928"
              alt="jalwagameszone"
              className="h-12 md:h-16 w-auto object-contain"
            />
          </div>
          <div className="flex items-center gap-3 md:gap-4">
            <Button
              onClick={handleButtonClick}
              variant="outline"
              className="text-sm md:text-base px-4 md:px-6 py-2 border-2 border-blue-500 text-blue-400 bg-transparent hover:bg-blue-500/10 transition-all duration-300 hover:scale-105 font-semibold"
            >
              Register
            </Button>
            <Button
              onClick={handleButtonClick}
              className="text-sm md:text-base px-4 md:px-6 py-2 bg-gradient-to-r from-blue-600 to-blue-700 hover:from-blue-700 hover:to-blue-800 text-white transition-all duration-300 hover:scale-105 shadow-md hover:shadow-lg hover:shadow-blue-500/50 font-semibold"
            >
              Login
            </Button>
          </div>
        </div>
      </div>
    </header>
  );
};

export default Header;
