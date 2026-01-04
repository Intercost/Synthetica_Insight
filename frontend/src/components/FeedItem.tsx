import React from 'react';

interface FeedItemProps {
  item: {
    id: string;
    title: string;
    summary: string;
    source: string;
    trustScore: number;
    url: string;
  };
}

const FeedItem: React.FC<FeedItemProps> = ({ item }) => {
  const trustColor = item.trustScore > 0.7 ? 'bg-green-100 text-green-800' : item.trustScore > 0.4 ? 'bg-yellow-100 text-yellow-800' : 'bg-red-100 text-red-800';

  return (
    <div className="bg-white rounded-lg shadow-md overflow-hidden flex flex-col">
      <div className="p-4 flex-grow">
        <h2 className="text-xl font-semibold text-gray-800 mb-2 hover:text-blue-600">
          <a href={item.url} target="_blank" rel="noopener noreferrer">{item.title}</a>
        </h2>
        <p className="text-gray-600 text-sm mb-3">Source: {item.source}</p>
        <p className="text-gray-700 leading-relaxed">{item.summary}</p>
      </div>
      <div className="p-4 border-t border-gray-200 flex justify-between items-center">
        <span className={`px-3 py-1 text-xs font-medium rounded-full ${trustColor}`}>
          Trust Score: {item.trustScore.toFixed(2)}
        </span>
        <a href={item.url} target="_blank" rel="noopener noreferrer" className="text-blue-500 hover:text-blue-700 text-sm font-medium">
          Read More
        </a>
      </div>
    </div>
  );
};

export default FeedItem;
