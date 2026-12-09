cmake_minimum_required(VERSION 3.9)
project(monadic)

set(CMAKE_CXX_STANDARD 11)
#set(CMAKE_EXE_LINKER_FLAGS -static)
set(CMAKE_LINK_LIBRARY_FLAG  -static)
set(CMAKE_BUILD_TYPE  Release)
#SET(CMAKE_CXX_FLAGS_RELEASE "$ENV{CXXFLAGS} -O3 -Wall")
add_executable(monadic main.cpp CMdMemory.cpp CMdMemory.h CMdNode.cpp CMdNode.h CMdCalculator.cpp CMdCalculator.h CMdProduceSK.cpp CMdProduceSK.h CMdStringToTree.cpp CMdStringToTree.h CMdCircle.cpp CMdCircle.h CMdTreeToString.cpp CMdTreeToString.h CMdParse.cpp CMdParse.h CMdSourceBuilder.cpp CMdSourceBuilder.h CMdProcess.cpp CMdProcess.h  CMdTimeCounter.cpp CMdTimeCounter.h CMdPoint.cpp CMdPoint.h CMdGlobal.cpp CMdGlobal.h CMdSolve.cpp CMdSolve.h CMdVarList.cpp CMdVarList.h CMdContext.cpp CMdContext.h CMdEquList.cpp CMdEquList.h CMdEqu.cpp CMdEqu.h CMdProcess_2.cpp CMdProcess_2.h)