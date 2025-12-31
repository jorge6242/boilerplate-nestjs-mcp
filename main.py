from pathlib import Path
import logging
import os
from mcp.server.fastmcp import FastMCP
from typing import Literal, Dict

# ------------------------------
# Logging configuration
# ------------------------------

SCRIPT_DIR = Path(__file__).resolve().parent
FRD_DIR = SCRIPT_DIR / "frd"

# ------------------------------
# MCP server base configuration
# ------------------------------

mcp = FastMCP("FRD-Orchestrator", json_response=True)


FRD_MAPPING: Dict[str, str] = {
    "00": "FRD-00-master-orchestration.md",
    "01": "FRD-01-boilerplate-core-products.md",
    "02": "FRD-02-products-database.md",
    "03": "FRD-03-auth-security.md",
    "04": "FRD-04-unit-testing.md",
}


def _setup_logging() -> logging.Logger:
    """
    Configure and return the logger for the FRD orchestrator.
    
    Returns:
        logging.Logger: Configured logger instance
    """
    log_level = os.getenv("FRD_ORCH_LOG_LEVEL", "INFO").upper()
    logger = logging.getLogger("frd_orchestrator")
    logger.setLevel(log_level)
    
    # Avoid adding multiple handlers if module is reloaded
    if not logger.handlers:
        handler = logging.StreamHandler()
        handler.setFormatter(
            logging.Formatter(
                "[FRD-Orchestrator] %(asctime)s | %(levelname)s | %(message)s",
                datefmt="%H:%M:%S",
            )
        )
        logger.addHandler(handler)
    
    return logger


def _read_frd_file(filename: str) -> str:
    """
    Reads an FRD from disk and returns it as string.

    Also writes logs to track which file was read,
    from which path and if there were any errors.
    """
    logger = _setup_logging()
    path = FRD_DIR / filename
    logger.info(f"Reading FRD from disk: {path}")

    try:
        content = path.read_text(encoding="utf-8")
        logger.debug(
            "FRD read successfully: %s (%d characters)",
            path.name,
            len(content),
        )
        return content
    except FileNotFoundError:
        logger.error("FRD not found: %s", path)
        raise
    except Exception as exc:
        logger.exception("Error reading FRD %s: %s", path, exc)
        raise

@mcp.tool()
def get_frd(
    frd_id: Literal["00", "01", "02", "03", "04"]
) -> str:
    """
    Returns the content of an FRD by id.
    00 -> FRD-00-master-orchestration.md
    01 -> FRD-01-boilerplate-core-products.md
    ...
    """
    logger = _setup_logging()
    logger.info("Tool get_frd requested with frd_id=%s", frd_id)
    if frd_id not in FRD_MAPPING:
        raise ValueError(f"Invalid FRD id: {frd_id}")
    filename = FRD_MAPPING[frd_id]
    return _read_frd_file(filename)


# ------------------------------
# Main entry point
# ------------------------------

def main() -> None:
    """
    Main entry point for the MCP FRD-Orchestrator server.
    
    Initializes and starts the server with proper error handling
    and graceful shutdown capabilities.
    """
    logger = _setup_logging()
    
    try:
        # Validate prerequisites
        if not FRD_DIR.exists():
            raise RuntimeError(f"FRD directory not found: {FRD_DIR}")
        
        # Start server
        log_level = os.getenv("FRD_ORCH_LOG_LEVEL", "INFO").upper()
        logger.info("Starting MCP FRD-Orchestrator server (stdio)")
        logger.info("FRD Directory: %s", FRD_DIR)
        logger.info("Log Level: %s", log_level)
        logger.info("Available FRDs: %s", list(FRD_MAPPING.keys()))
        
        mcp.run()
        
    except KeyboardInterrupt:
        logger.info("Server shutdown requested by user")
    except Exception as exc:
        logger.exception("Failed to start MCP server: %s", exc)
        raise
    finally:
        logger.info("MCP FRD-Orchestrator server stopped")


if __name__ == "__main__":
    main()