
import { Routes, Route } from "react-router-dom";

import Home from "./pages/Home";
import Login from "./pages/Login";
import Register from "./pages/Register";
import Profile from "./pages/Profile";
import Search from "./pages/Search";
import Discover from "./pages/Discover";
import Notifications from "./pages/Notifications";

function App() {
 return (
  <Routes>
   <Route path="/" element={<Home />} />
   <Route path="/login" element={<Login />} />
   <Route path="/register" element={<Register />} />
   <Route path="/profile" element={<Profile />} />
   <Route path="/search" element={<Search />} />
   <Route path="/discover" element={<Discover />} />
   <Route path="/notifications" element={<Notifications />} />
  </Routes>
 );
}

export default App;