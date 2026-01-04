import React, { ReactNode } from 'react';

interface LayoutProps {
  children: ReactNode;
}

export default function Layout({ children }: LayoutProps) {
  return (
    <div className="min-h-screen bg-gray-100">
      <header className="bg-white shadow-sm p-4">
        <nav className="container mx-auto flex justify-between items-center">
          <h1 className="text-2xl font-bold text-blue-600">Synthetica Insight</h1>
          <ul className="flex space-x-4">
            <li><a href="/dashboard" className="text-gray-600 hover:text-blue-600">Dashboard</a></li>
            <li><a href="#" className="text-gray-600 hover:text-blue-600">Knowledge Graph</a></li>
            <li><a href="#" className="text-gray-600 hover:text-blue-600">Settings</a></li>
          </ul>
        </nav>
      </header>
      <main>
        {children}
      </main>
      <footer className="bg-gray-800 text-white p-4 text-center mt-8">
        &copy; {new Date().getFullYear()} Synthetica Insight. All rights reserved.
      </footer>
    </div>
  );
}