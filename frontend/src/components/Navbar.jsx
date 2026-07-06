import { FaBell } from "react-icons/fa";

function Navbar() {
 return (
  <div className="navbar">

   <h2>SocialMedia</h2>

   <input
    type="text"
    placeholder="Search users..."
   />

   <FaBell size={20} />

  </div>
 );
}

export default Navbar;