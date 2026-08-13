import React from 'react'
import {BrowserRouter, Routes, Route} from "react-router-dom";
import Home from './components/screen/Home';
import Header from './components/Header';

function App() {
  return (

    <>
    <BrowserRouter>
    <Header/>
    <Routes>
      <Route exact path="/" element={<Home/>}></Route>
    </Routes>
    
    </BrowserRouter>
    
    </>
   
  )
}

export default App
