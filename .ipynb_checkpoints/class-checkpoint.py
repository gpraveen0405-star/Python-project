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
   "execution_count": 8,
   "id": "6481869c-2803-4fc7-94cc-cde231b5c89b",
   "metadata": {},
   "outputs": [
    {
     "ename": "IndentationError",
     "evalue": "unindent does not match any outer indentation level (<string>, line 7)",
     "output_type": "error",
     "traceback": [
      "  \u001b[36mFile \u001b[39m\u001b[32m<string>:7\u001b[39m\n\u001b[31m    \u001b[39m\u001b[31mdef deta(self):\u001b[39m\n                   ^\n\u001b[31mIndentationError\u001b[39m\u001b[31m:\u001b[39m unindent does not match any outer indentation level\n"
     ]
    }
   ],
   "source": [
    "class Userdata:\n",
    "    def __init__(self,name,course):\n",
    "\n",
    "        self.name = name\n",
    "        self.course = course\n",
    "\n",
    "     def deta(self):\n",
    "         print(\"instution name is\", self.name, \"course name is\", self.course)\n",
    "\n",
    "user = input(\"Enter the name:\")\n",
    "course = input(\"Enter the course:\")\n",
    "         "
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "396434f7-3c05-4fcf-a82b-774c55b731c1",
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
