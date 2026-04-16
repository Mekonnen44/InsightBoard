import Head from 'next/head';
import UploadForm from '../components/UploadForm';

export default function Home() {
  return (
    <div>
      <Head>
        <title>InsightBoard</title>
      </Head>
      <main>
        <h1>Welcome to InsightBoard</h1>
        <UploadForm />
      </main>
    </div>
  );
}