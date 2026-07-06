import {
 FaHome,
 FaCompass,
 FaUser,
 FaSearch
} from "react-icons/fa";

function Sidebar() {
 return (
  <div className="sidebar">

   <h2>SocialMedia</h2>

   <a href="/">
    <FaHome /> Home
   </a>

   <a href="/discover">
    <FaCompass /> Discover
   </a>

   <a href="/search">
    <FaSearch /> Search
   </a>

   <a href="/profile">
    <FaUser /> Profile
   </a>

  </div>
 );
}

export default Sidebar;