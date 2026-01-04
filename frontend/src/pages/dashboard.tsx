import { useQuery } from '@apollo/client';
import { GET_PERSONALIZED_FEED } from '@/graphql/queries';
import FeedItem from '@/components/FeedItem';

interface FeedItemType {
  id: string;
  title: string;
  summary: string;
  source: string;
  trustScore: number;
  url: string;
}

export default function Dashboard() {
  // In a real app, userId would come from auth context
  const userId = 'user123'; 
  const { loading, error, data } = useQuery<{ personalizedFeed: FeedItemType[] }>(GET_PERSONALIZED_FEED, {
    variables: { userId },
  });

  if (loading) return <p className="text-center mt-8">Loading personalized feed...</p>;
  if (error) return <p className="text-center mt-8 text-red-500">Error loading feed: {error.message}</p>;

  return (
    <div className="container mx-auto p-4">
      <h1 className="text-3xl font-bold mb-6 text-gray-800">Your Personalized Insight Dashboard</h1>
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        {data?.personalizedFeed.map((item) => (
          <FeedItem key={item.id} item={item} />
        ))}
      </div>
    </div>
  );
}