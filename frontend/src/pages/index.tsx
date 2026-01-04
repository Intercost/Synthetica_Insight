import Head from 'next/head';
import Link from 'next/link';

export default function Home() {
  return (
    <div className="flex flex-col items-center justify-center min-h-screen py-2 bg-gray-50">
      <Head>
        <title>Synthetica Insight</title>
        <link rel="icon" href="/favicon.ico" />
      </Head>

      <main className="flex flex-col items-center justify-center w-full flex-1 px-20 text-center">
        <h1 className="text-6xl font-bold text-gray-800">
          Welcome to <span className="text-blue-600">Synthetica Insight</span>
        </h1>

        <p className="mt-3 text-2xl text-gray-600">
          Your personalized intelligence platform.
        </p>

        <div className="flex flex-wrap items-center justify-around max-w-4xl mt-6 sm:w-full">
          <Link href="/dashboard" className="p-6 mt-6 text-left border w-96 rounded-xl hover:text-blue-600 focus:text-blue-600">
            <h3 className="text-2xl font-bold">Go to Dashboard &rarr;</h3>
            <p className="mt-4 text-xl">
              Access your curated feed, summaries, and knowledge graph.
            </p>
          </Link>

          <a href="#" className="p-6 mt-6 text-left border w-96 rounded-xl hover:text-blue-600 focus:text-blue-600">
            <h3 className="text-2xl font-bold">Learn More &rarr;</h3>
            <p className="mt-4 text-xl">
              Discover how Synthetica Insight fights information overload.
            </p>
          </a>
        </div>
      </main>
    </div>
  );
}