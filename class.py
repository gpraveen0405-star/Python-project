{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 2,
   "id": "b982f35b-ffc0-4942-b804-f5ed5dacfe63",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Hello world\n"
     ]
    }
   ],
   "source": [
    "class sample: \n",
    "    def greeting(self):\n",
    "        print(\"Hello world\")\n",
    "obj = sample()\n",
    "obj.greeting()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 4,
   "id": "29f0718a-9df5-4fd5-a23f-9ecc0f793b15",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "praveenkumar\n"
     ]
    }
   ],
   "source": [
    "class sample:\n",
    "    def name(self):\n",
    "        print(\"praveenkumar\")\n",
    "obj = sample()\n",
    "obj.name()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 14,
   "id": "903cf138-4b53-462a-aac7-7307a888d557",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "hari 30\n"
     ]
    }
   ],
   "source": [
    "class Samplevar:\n",
    "    def __init__(self):\n",
    "        self.var_name = \"hari\"\n",
    "        self.age = 30\n",
    "        print(self.var_name, self.age)\n",
    "obj = Samplevar()\n",
    "\n",
    "            \n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 14,
   "id": "6481869c-2803-4fc7-94cc-cde231b5c89b",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "<bound method Userdata.data of <__main__.Userdata object at 0x0000022C6BE45A90>>"
      ]
     },
     "execution_count": 14,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "class Userdata:\n",
    "    def __init__(self):\n",
    "\n",
    "        self.name = \"tec\"\n",
    "        self.course = \"GenAI\"\n",
    "\n",
    "    def data(self):\n",
    "        print(\"instution name is\", self.name, \"course name is\", self.course)\n",
    "\n",
    "user = Userdata()\n",
    "user.data     "
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 15,
   "id": "396434f7-3c05-4fcf-a82b-774c55b731c1",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "instution name is tec course name is GenAI\n"
     ]
    }
   ],
   "source": [
    "class Userdata:\n",
    "    def __init__(self):\n",
    "\n",
    "        self.name = \"tec\"\n",
    "        self.course = \"GenAI\"\n",
    "\n",
    "    def data(self):\n",
    "        print(\"instution name is\", self.name, \"course name is\", self.course)\n",
    "\n",
    "user = Userdata()\n",
    "user.data()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 17,
   "id": "63380e51-8969-48a7-befa-8426b0d6d2f6",
   "metadata": {},
   "outputs": [
    {
     "name": "stdin",
     "output_type": "stream",
     "text": [
      "Enter the name: tec\n",
      "Enter the course: GenAI\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "instution name is tec course name is GenAI\n"
     ]
    }
   ],
   "source": [
    "class Userdata:\n",
    "    def __init__(self,name,course):\n",
    "\n",
    "        self.name = \"tec\"\n",
    "        self.course = \"GenAI\"\n",
    "\n",
    "    def data(self):\n",
    "        print(\"instution name is\", self.name, \"course name is\", self.course)\n",
    "name = input(\"Enter the name:\")\n",
    "course = input(\"Enter the course:\")\n",
    "user = Userdata(name,course)\n",
    "user.data()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "6a337c0b-88bb-4ac4-8725-7bd92c7cdedb",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3 (ipykernel)",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.14.9"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
