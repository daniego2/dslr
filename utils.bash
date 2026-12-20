#!/bin/bash

create () {
        python3 -m venv .venv
        echo "Venv created"
}

activate () {
        source .venv/bin/activate
        echo "Venv activated"
        pip install -r requirements.txt
        echo "Venv dependencies installed"
}