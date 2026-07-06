
import { useEffect, useState } from "react";

import API from "../services/api";

import Navbar from "../components/Navbar";
import Sidebar from "../components/Sidebar";
import StatsCards from "../components/StatsCards";
import CreatePost from "../components/CreatePost";
import PostCard from "../components/PostCard";
import RightPanel from "../components/RightPanel";

function Home() {

 const [posts, setPosts] = useState([]);

 useEffect(() => {

  API.get("/api/posts/")
   .then((response) => {

    setPosts(
      response.data
    );

   });

 }, []);

 return (

  <div className="layout">

   <Sidebar />

   <div className="main">

    <Navbar />

    <StatsCards />

    <CreatePost />

    {
      posts.map((post) => (

       <PostCard
        key={post.id}
        post={post}
       />

      ))
    }

   </div>

   <RightPanel />

  </div>

 );

}

export default Home;