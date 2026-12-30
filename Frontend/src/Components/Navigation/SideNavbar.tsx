import NavItem from "./NavItem";
import { BsBank, BsJournalText } from "react-icons/bs";
import { FaCreditCard, FaEnvelope, FaUsers } from "react-icons/fa";
import { FaHandHoldingDollar } from "react-icons/fa6";
import { LuBookOpen, LuTrendingUp } from "react-icons/lu";
import { MdDashboard, MdPostAdd } from "react-icons/md";
import { TbDatabaseImport } from "react-icons/tb";
import { Link } from "react-router-dom";
import { FaRupeeSign } from "react-icons/fa";

function SideNavbar() {
    return (
        <ul>
            <li>
                <Link to="/">
                    <NavItem Icon={MdDashboard} name="Dashboard" onClick={() => { }} />
                </Link>
            </li>
            <li>
                <Link to="/transaction-canvas">
                    <NavItem Icon={FaRupeeSign} name="Operations" onClick={() => { }} />
                </Link>
            </li>
            <li>
                <Link to="/ledger-accounts">
                    <NavItem Icon={LuBookOpen} name="Ledger Accounts" onClick={() => { }} />
                </Link>
            </li>
            <li>
                <Link to="/accounts">
                    <NavItem Icon={BsBank} name="Accounts" onClick={() => { }} />
                </Link>
            </li>
            <li>
                <Link to="/credit-cards">
                    <NavItem Icon={FaCreditCard} name="Credit Cards" onClick={() => { }} />
                </Link>
            </li>
            <li>
                <Link to="/loans">
                    <NavItem Icon={FaHandHoldingDollar} name="Loans" onClick={() => { }} />
                </Link>
            </li>
            <li>
                <Link to="/investments">
                    <NavItem Icon={LuTrendingUp} name="Investments" onClick={() => { }} />
                </Link>
            </li>
            <li>
                <Link to="/counter-parties">
                    <NavItem Icon={FaUsers} name="Counter Parties" onClick={() => { }} />
                </Link>
            </li>
            <li>
                <Link to="/journal-entries">
                    <NavItem Icon={BsJournalText} name="Journal Entries" onClick={() => { }} />
                </Link>
            </li>
            <li>
                <Link to="/postings">
                    <NavItem Icon={MdPostAdd} name="Postings" onClick={() => { }} />
                </Link>
            </li>
            <li>
                <Link to="/gmail-transactions">
                    <NavItem Icon={FaEnvelope} name="Gmail Transactions" onClick={() => { }} />
                </Link>
            </li>
            <li>
                <Link to="/raw-transactions">
                    <NavItem Icon={TbDatabaseImport} name="Raw Transactions" onClick={() => { }} />
                </Link>
            </li>
        </ul>
    );
}

export default SideNavbar;
