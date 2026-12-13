import React from 'react';
import { cn } from '@/lib/utils';

interface HeaderProps {
  className?: string;
}

const Header = ({ className }: HeaderProps) => {
  return (
    <header className={cn("w-full py-3 text-center", className)}>
      <a href="#main" className="sr-only focus:not-sr-only focus:absolute focus:left-4 focus:top-2 focus:z-50 focus:bg-[#0B6A99] focus:text-white focus:px-4 focus:py-2 focus:rounded">
        Skip to form
      </a>
      <div className="container mx-auto px-4">
        <a href="../index.html" className="inline-flex items-center min-h-[44px] mb-2" aria-label="OuraNoir home">
          <svg className="logo-lockup" role="img" aria-label="OuraNoir"><use href={`../img/logo.svg?v=${__LOGO_VERSION__}#logo-lockup`} /></svg>
        </a>
        <h1 className="text-3xl md:text-4xl font-bold text-dark font-display">
          Start Your <span className="italic text-[#A97A31]">Application</span>
        </h1>
        <p className="mt-1 text-secondary max-w-2xl mx-auto text-sm">
          Tell us about you and your page. Every application is read by a real person, and everything you share stays confidential.
        </p>
        <ul className="apply-chips" aria-label="About this application">
          <li>Free to apply</li>
          <li>About 5 minutes</li>
          <li>Reviewed personally</li>
          <li>18+ only</li>
        </ul>
      </div>
    </header>
  );
};

export default Header;
